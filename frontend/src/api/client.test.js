import { describe, expect, it } from "vitest";
import { parseStatements } from "./client";

describe("parseStatements", () => {
  it("removes blank and too-short lines", () => {
    expect(parseStatements("Useful feedback\n\n x \nAnother issue")).toEqual([
      { text: "Useful feedback", source: "dashboard" },
      { text: "Another issue", source: "dashboard" },
    ]);
  });

  it("trims each statement", () => {
    expect(parseStatements("  The report is slow.  ")[0].text).toBe("The report is slow.");
  });
});

