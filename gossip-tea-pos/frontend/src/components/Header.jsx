export default function Header({ mode, tableNo, total, onModeChange, onTableChange }) {
  return (
    <header className="pos-header">
      <div>
        <h1>Gossip Tea POS</h1>
        <div className="mode-switch">
          {["DINE_IN", "TAKEAWAY"].map((value) => (
            <button
              key={value}
              className={mode === value ? "active" : ""}
              onClick={() => onModeChange(value)}
            >
              {value.replace("_", " ")}
            </button>
          ))}
        </div>
      </div>
      <div className="table-input">
        <label htmlFor="table">Table</label>
        <input id="table" value={tableNo} onChange={(e) => onTableChange(e.target.value)} placeholder="T1" />
      </div>
      <div className="total-display">
        <span>Total</span>
        <strong>Rs. {total.toFixed(2)}</strong>
      </div>
    </header>
  );
}
