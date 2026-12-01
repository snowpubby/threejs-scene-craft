// Events use integer simulation ticks. Reset must recreate the seeded initial state.
export function makeReplay({ hz = 60, events = [], reset, step }) {
  const ordered = [...events].sort((a, b) => a.tick - b.tick);
  if (!(Number.isInteger(hz) && hz > 0) ||
      ordered.some(event => !Number.isSafeInteger(event.tick) || event.tick < 0)) {
    throw new Error("Expected a positive integer frequency and nonnegative integer ticks");
  }
  let tick = 0;
  let nextEvent = 0;
  reset();
  return function advanceTo(seconds) {
    if (!Number.isFinite(seconds) || seconds < 0) throw new Error("Invalid replay time");
    const end = Math.floor(seconds * hz + 1e-9);
    if (end < tick) {
      reset();
      tick = 0;
      nextEvent = 0;
    }
    while (tick < end) {
      const first = nextEvent;
      while (nextEvent < ordered.length && ordered[nextEvent].tick === tick) nextEvent++;
      step(1 / hz, ordered.slice(first, nextEvent), tick);
      tick++;
    }
  };
}
