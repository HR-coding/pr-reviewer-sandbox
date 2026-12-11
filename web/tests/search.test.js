import { test } from "node:test";
import assert from "node:assert/strict";

import { highlight } from "../search.js";

test("highlight marks the first match, ignoring case", () => {
  assert.equal(highlight("The Hobbit", "hob"), "The <mark>Hob</mark>bit");
  assert.equal(highlight("Dune", "x"), "Dune");
  assert.equal(highlight("Dune", ""), "Dune");
});
