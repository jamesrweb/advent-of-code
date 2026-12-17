import * as fs from "node:fs/promises";
import * as os from "node:os";

/**
 * Loads and parses the container IDs from the input file.
 *
 * @return {Promise<number[]>}
 */
async function fetchContainerIds() {
  const containerIds = await fs.readFile("input.txt", "utf8");

  return containerIds
    .trim()
    .split(os.EOL)
    .map((line) => line.trim())
    .map((line) => Number.parseInt(line, 10));
}

/**
 * Calculates the product of the three most relevant container IDs.
 *
 * The container IDs are counted and then sorted by how often they occur:
 *
 * - The 3 most frequent first for part one.
 * - The 3 least frequent first for part two.
 *
 * These are subsequently multiplied together.
 *
 * @param {number[]} containerIds
 * @param {boolean} isPartOne
 *
 * @return {number}
 */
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
