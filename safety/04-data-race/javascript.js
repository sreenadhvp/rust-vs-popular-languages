// JS worker threads sharing memory: non-atomic ++ on a SharedArrayBuffer races.
const { Worker, isMainThread, workerData } = require("worker_threads");
const N = 1_000_000;
if (isMainThread) {
  const shared = new Int32Array(new SharedArrayBuffer(4));
  let done = 0;
  for (let i = 0; i < 4; i++) {
    new Worker(__filename, { workerData: shared.buffer }).on("exit", () => {
      if (++done === 4) {
        const got = shared[0];
        console.log(`JS     : expected 4000000, got ${got}${got === 4 * N ? "" : "   <- lost updates"}`);
      }
    });
  }
} else {
  const a = new Int32Array(workerData);
  for (let i = 0; i < N; i++) a[0]++;
}
