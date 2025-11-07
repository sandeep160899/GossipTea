import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import MenuGrid from "../MenuGrid.jsx";

describe("MenuGrid", () => {
  const baseProps = {
    categories: [{ id: 1, name: "Tea" }],
    items: [{ id: 10, category_id: 1, name: "Masala Tea", is_active: true }],
    variants: [{ id: 100, item_id: 10, name: "Small", price_incl: "12.00" }],
  };

  it("renders categories and variants", () => {
    render(<MenuGrid {...baseProps} onAdd={() => {}} />);
    expect(screen.getByText("Tea")).toBeInTheDocument();
    expect(screen.getByText(/Small/)).toBeInTheDocument();
  });

  it("fires callbacks when variant clicked", () => {
    const onAdd = vi.fn();
    render(<MenuGrid {...baseProps} onAdd={onAdd} />);
    fireEvent.click(screen.getByText(/Small/));
    expect(onAdd).toHaveBeenCalledWith(100);
  });
});
