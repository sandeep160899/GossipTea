import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import Cart from "../Cart.jsx";

describe("Cart", () => {
  it("shows line totals and checkout button", () => {
    const lines = [
      { variantId: 1, itemName: "Masala Tea", variantName: "Small", qty: 2, price: 12 },
      { variantId: 2, itemName: "Ginger Tea", variantName: "Large", qty: 1, price: 20 },
    ];
    render(
      <Cart
        lines={lines}
        total={44}
        onIncrement={() => {}}
        onDecrement={() => {}}
        onRemove={() => {}}
        onCheckout={() => {}}
      />,
    );
    expect(screen.getByText("Rs. 44.00")).toBeInTheDocument();
    expect(screen.getByText("Checkout")).toBeEnabled();
  });
});
