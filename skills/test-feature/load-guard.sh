#!/usr/bin/env bash
# Keeps heavy local work from taking the user's machine down.
#   load-guard.sh check                 exit 1 when the machine is busy, short of memory, or the user is on a call
#   load-guard.sh run <cmd...>          check, then run inside claude-work.slice (hard memory and CPU limit, low priority)
#                                       RUN_MEMORY=1500M caps this one command, so a runaway browser cannot take the stack with it
#   load-guard.sh containers <regex>    cap the memory and CPU of matching containers and let the watcher pause them
#   load-guard.sh watch | unwatch       start / stop the watcher; `run` starts it itself
#   load-guard.sh call on | off         pause everything by hand / go on (a microphone in use pauses by itself)
#   load-guard.sh status | stop         show what runs and what it uses / stop all of it
set -u
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}
export DBUS_SESSION_BUS_ADDRESS=${DBUS_SESSION_BUS_ADDRESS:-unix:path=$XDG_RUNTIME_DIR/bus}
SLICE=claude-work.slice; WATCH=claude-load-watch; STATE=$XDG_RUNTIME_DIR/claude-load-guard
SLICE_MEMORY=${SLICE_MEMORY:-6G}; SLICE_CPU=400%; CONTAINER_MEMORY=${CONTAINER_MEMORY:-900m}; CONTAINER_CPUS=${CONTAINER_CPUS:-1}
START_FREE_MB=8000; PAUSE_FREE_MB=5000; KILL_FREE_MB=3000
mkdir -p "$STATE"; touch "$STATE/containers"
flag() { cat "$STATE/$1" 2>/dev/null; }
paused() { [ -n "$(flag paused)" ]; }
free_mb() { awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo; }
load_pct() { awk -v n="$(nproc)" '{print int($1*100/n)}' /proc/loadavg; }
stall() { awk '/^some/{split($2,a,"="); print int(a[2])}' /proc/pressure/memory; }
on_call() { [ "$(flag on-call)" = on ] || [ -n "$(timeout 3 pactl list source-outputs short 2>/dev/null)" ]; }
mine() { while read -r re; do [ -n "$re" ] && timeout 10 docker ps --format '{{.Names}}' | grep -E "$re"; done < "$STATE/containers" | sort -u; }
say() { echo "$(date +%T) $*" >> "$STATE/log"; }
limits() { systemctl --user set-property --runtime $SLICE MemoryMax=$SLICE_MEMORY MemorySwapMax=0 CPUQuota=$SLICE_CPU CPUWeight=10 IOWeight=10; }
check() {
  local why=""; on_call && why="the user is on a call; "
  [ "$(free_mb)" -lt $START_FREE_MB ] && why+="only $(free_mb) MB available, need $START_FREE_MB; "
  [ "$(load_pct)" -gt 60 ] && why+="load is $(load_pct)% of the cores; "
  [ -n "$why" ] && { echo "NOT NOW: $why"; return 1; }; echo "ok: $(free_mb) MB available, load $(load_pct)%"
}
pause_all() { paused && return; echo "$1" > "$STATE/paused"; say "pause: $1"; systemctl --user freeze $SLICE 2>/dev/null; for c in $(mine); do timeout 10 docker pause "$c" >/dev/null 2>&1; done; }
resume_all() { paused || return; for c in $(mine); do timeout 10 docker unpause "$c" >/dev/null 2>&1; done; systemctl --user thaw $SLICE 2>/dev/null; : > "$STATE/paused"; say "resume"; }
stop_all() { systemctl --user thaw $SLICE 2>/dev/null; systemctl --user stop $SLICE 2>/dev/null; for c in $(mine); do docker unpause "$c" >/dev/null 2>&1; docker stop -t 5 "$c" >/dev/null 2>&1; done; : > "$STATE/paused"; }
watch_loop() {
  say "watching"; trap 'resume_all' EXIT
  while :; do
    f=$(free_mb)
    if [ "$f" -lt $KILL_FREE_MB ]; then say "KILLED everything: $f MB available"; stop_all
    elif on_call; then pause_all "call"
    elif [ "$f" -lt $PAUSE_FREE_MB ] || [ "$(stall)" -gt 10 ]; then pause_all "$f MB available, memory stall $(stall)%"
    elif paused && [ "$f" -gt $((PAUSE_FREE_MB + 1500)) ]; then resume_all; fi
    sleep 3
  done
}
watch() { systemctl --user is-active -q $WATCH || systemd-run --user --quiet --collect --unit=$WATCH "$(readlink -f "$0")" _watch; }
case ${1:-} in
  check) check;;
  run) shift; check || exit 75; limits; watch; exec systemd-run --user --scope --quiet --slice=$SLICE -p MemoryMax="${RUN_MEMORY:-infinity}" nice -n 15 "$@";;
  containers) grep -qxF -- "$2" "$STATE/containers" || echo "$2" >> "$STATE/containers"; for c in $(docker ps -a --format '{{.Names}}' | grep -E "$2"); do docker update --memory "$CONTAINER_MEMORY" --memory-swap "$CONTAINER_MEMORY" --cpus "$CONTAINER_CPUS" "$c" >/dev/null && echo "capped $c"; done; watch;;
  call) echo "$2" > "$STATE/on-call";;
  watch) watch;; _watch) watch_loop;; unwatch) systemctl --user stop $WATCH;;
  status) check; paused && echo "PAUSED: $(flag paused)"; echo "slice: $(systemctl --user show $SLICE -p MemoryCurrent --value | awk '{print int($1/1048576)" MB"}') of $SLICE_MEMORY"; echo "watcher: $(systemctl --user is-active $WATCH)"; mine | tr '\n' ' '; echo; tail -5 "$STATE/log" 2>/dev/null;;
  stop) stop_all; echo stopped;;
  *) sed -n 2,10p "$0"; exit 2;;
esac
