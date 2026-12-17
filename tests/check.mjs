import assert from "node:assert/strict";
import { Petlium, PetliumError } from "../typescript/dist/index.js";
const c = new Petlium();
const filters = { q: "żółć & +", has_breeds: true, lang: "pl", limit: 1 };
const page = await c.listSpecies(filters);
const id = page.data[0].id;
assert.equal(page.data[0].name, "Pies");
await c.listSpecies({ ...filters, cursor: page.next_cursor });
await c.getSpecies(id, { lang: "pl" });
await c.listBreeds(id, { kind: "mixed" });
await c.getBreed(id);
await c.listTaxa({ rank: "genus" });
await c.getTaxon(id);
assert.equal((await c.listBloodGroups(id, { group_id: "a/b" })).evidence_status, "unknown");
assert.equal((await c.listAnimalColors({ breed_id: id, category: "coat", strict: true })).data[0].category, "coat");
for (const method of [
  "listAnimalMeasurements",
  "listAnimalSizes",
  "listLifeExpectancy",
  "listLifeStages",
  "listCoatTypes",
  "listEyeColors",
  "listDistinctiveFeatures",
]) {
  const page = await c[method]({ species_id: id, lang: "pl", limit: 1 });
  assert.deepEqual(page.data[0].sources, ["fixture"]);
  assert.equal(page.next_cursor, "a+b=/&");
}
for (const status of [429, 302]) {
  await assert.rejects(c.listSpecies(), e => e instanceof PetliumError &&
    e.status === status && (status !== 429 || e.retryAfter === "17"));
}
