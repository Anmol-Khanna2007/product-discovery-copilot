# Accessibility Review

The MVP is designed so its primary workflow can be completed without a mouse.

## Implemented checks

- A skip link moves focus directly to the main content.
- Every form control has a visible label and related guidance.
- Loading updates use `aria-live` and `aria-busy`.
- Errors use an alert role and include recovery instructions.
- Tables use column headers and remain scrollable at narrow widths.
- Status is communicated with text in addition to color.
- Focus indicators remain visible on interactive elements.
- Reduced-motion preferences disable decorative animation.

## Manual test script

1. Reload and press Tab. Confirm that the skip link appears.
2. Complete and submit the form using only the keyboard.
3. Confirm that focus is never trapped.
4. Zoom to 200 percent and check that no action is lost.
5. Use a screen reader to confirm the loading and error announcements.

