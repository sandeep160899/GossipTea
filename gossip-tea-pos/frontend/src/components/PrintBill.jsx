export default function PrintBill({ order }) {
  if (!order) return null;

  return (
    <div className="print-controls">
      <button onClick={() => window.print()}>Print Bill</button>
      <div className="printable" aria-hidden="true">
        <h2>Gossip Tea</h2>
        <p>Order #{order.order_id}</p>
        <p>
          Mode: {order.order_mode} | Table: {order.table_no || "-"}
        </p>
        <table>
          <thead>
            <tr>
              <th>Item</th>
              <th>Qty</th>
              <th>Total</th>
            </tr>
          </thead>
          <tbody>
            {(order.lines || []).map((line) => (
              <tr key={line.variantId}>
                <td>
                  {line.itemName} - {line.variantName}
                </td>
                <td>{line.qty}</td>
                <td>Rs. {(line.price * line.qty).toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <div className="totals">
          <p>Subtotal: Rs. {Number(order.subtotal).toFixed(2)}</p>
          <p>Tax: Rs. {Number(order.tax).toFixed(2)}</p>
          <p>Total: Rs. {Number(order.total).toFixed(2)}</p>
        </div>
      </div>
    </div>
  );
}
