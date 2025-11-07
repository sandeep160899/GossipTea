import { useState, useEffect } from "react";

export default function PaymentSheet({ open, total, onClose, onPay, defaultMode = "UPI" }) {
  const [mode, setMode] = useState(defaultMode);
  const [amount, setAmount] = useState(total);

  useEffect(() => {
    setAmount(total);
  }, [total]);

  if (!open) return null;

  return (
    <div className="payment-sheet">
      <div className="sheet">
        <h3>Collect Payment</h3>
        <label>
          Mode
          <select value={mode} onChange={(e) => setMode(e.target.value)}>
            <option value="UPI">UPI</option>
            <option value="CASH">Cash</option>
          </select>
        </label>
        <label>
          Amount
          <input type="number" value={amount} onChange={(e) => setAmount(Number(e.target.value))} min="0" />
        </label>
        <div className="sheet-actions">
          <button onClick={onClose}>Cancel</button>
          <button
            onClick={() => onPay({ mode, amount: Number(amount) })}
            disabled={!amount || Number(amount) < total}
          >
            Confirm
          </button>
        </div>
      </div>
    </div>
  );
}
