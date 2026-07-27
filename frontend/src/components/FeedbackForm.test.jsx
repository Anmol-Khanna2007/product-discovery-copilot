import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { FeedbackForm } from "./FeedbackForm";

describe("FeedbackForm", () => {
  it("submits parsed feedback", () => {
    const analyze = vi.fn();
    render(
      <FeedbackForm
        value={"The page is slow.\nCalendar export is useful."}
        onChange={() => {}}
        onAnalyze={analyze}
        loading={false}
      />,
    );

    fireEvent.click(screen.getByRole("button", { name: "Analyze feedback" }));
    expect(analyze).toHaveBeenCalledWith([
      { text: "The page is slow.", source: "dashboard" },
      { text: "Calendar export is useful.", source: "dashboard" },
    ]);
  });

  it("announces loading and disables repeated submission", () => {
    render(
      <FeedbackForm
        value="The page is slow."
        onChange={() => {}}
        onAnalyze={() => {}}
        loading
      />,
    );
    expect(screen.getByRole("button", { name: "Analyzing…" })).toBeDisabled();
  });
});

