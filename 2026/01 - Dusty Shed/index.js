import * as fs from "node:fs/promises";
import * as os from "node:os";

async function fetchContainerIds() {
  const containerIds = await fs.readFile("input.txt", "utf8");

  return containerIds
    .trim()
    .split(os.EOL)
    .map((line) => line.trim())
    .map((line) => Number.parseInt(line, 10));
}

function solve(containerIds, isPartOne) {
  const counts = containerIds.reduce((counts, containerId) => {
    const current = counts.get(containerId) ?? 0;

    return counts.set(containerId, current + 1);
  }, new Map());

  const relevant = Array.from(counts.entries())
    .toSorted(([, leftCount], [, rightCount]) => {
      return isPartOne ? rightCount - leftCount : leftCount - rightCount;
    })
    .slice(0, 3);

  return relevant.reduce((count, entry) => count * entry[0], 1);
}

async function main() {
  const containerIds = await fetchContainerIds();

  console.log({
    part_one: solve(containerIds, true),
    part_two: solve(containerIds, false),
  });
}

await main();
