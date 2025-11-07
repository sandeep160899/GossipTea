export default function Cart({ lines, total, onIncrement, onDecrement, onRemove, onCheckout, disabled }) {
  return (
    <section className="cart-panel">
      <h2>Cart</h2>
      <div className="cart-lines">
        {lines.length === 0 && <p className="empty">Add items to start an order.</p>}
        {lines.map((line) => (
          <div key={line.variantId} className="cart-line">
            <div>
              <strong>
                {line.itemName} - {line.variantName}
              </strong>
              <p>Rs. {Number(line.price || 0).toFixed(2)}</p>
            </div>
            <div className="actions">
              <button onClick={() => onDecrement(line.variantId)}>-</button>
              <span>{line.qty}</span>
              <button onClick={() => onIncrement(line.variantId)}>+</button>
              <button onClick={() => onRemove(line.variantId)}>x</button>
            </div>
          </div>
        ))}
      </div>
      <div className="cart-footer">
        <div>
          <span>Total</span>
          <strong>Rs. {total.toFixed(2)}</strong>
        </div>
        <button onClick={onCheckout} disabled={disabled || lines.length === 0}>
          Checkout
        </button>
      </div>
    </section>
  );
}
