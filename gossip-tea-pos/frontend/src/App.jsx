import { useEffect, useMemo, useState } from "react";
import Header from "./components/Header.jsx";
import MenuGrid from "./components/MenuGrid.jsx";
import Cart from "./components/Cart.jsx";
import PaymentSheet from "./components/PaymentSheet.jsx";
import PrintBill from "./components/PrintBill.jsx";
import { fetchMenu, createOrder, payOrder } from "./api.js";

const emptyMenu = { categories: [], items: [], variants: [], modifiers: [] };

export default function App() {
  const [menu, setMenu] = useState(emptyMenu);
  const [cart, setCart] = useState([]);
  const [mode, setMode] = useState("DINE_IN");
  const [tableNo, setTableNo] = useState("");
  const [pendingOrder, setPendingOrder] = useState(null);
  const [printOrder, setPrintOrder] = useState(null);
  const [isPaying, setIsPaying] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchMenu()
      .then((data) => setMenu(data))
      .catch(() => setError("Unable to load menu"));
  }, []);

  const itemsMap = useMemo(() => {
    const map = {};
    menu.items.forEach((item) => {
      map[item.id] = item;
    });
    return map;
  }, [menu.items]);

  const variantMap = useMemo(() => {
    const map = {};
    menu.variants.forEach((variant) => {
      map[variant.id] = variant;
    });
    return map;
  }, [menu.variants]);

  const detailedCart = cart.map((line) => {
    const variant = variantMap[line.variantId];
    if (!variant) {
      return { ...line, itemName: "Item", variantName: "Variant", price: 0 };
    }
    const item = itemsMap[variant.item_id] || {};
    return {
      ...line,
      variantName: variant.name,
      price: Number(variant.price_incl),
      itemName: item.name || "Item",
    };
  });

  const total = detailedCart.reduce((sum, line) => sum + (line.price || 0) * line.qty, 0);

  const updateQty = (variantId, delta) => {
    setCart((prev) =>
      prev
        .map((line) =>
          line.variantId === variantId ? { ...line, qty: Math.max(1, line.qty + delta) } : line,
        )
        .filter((line) => line.qty > 0),
    );
  };

  const addVariant = (variantId) => {
    setCart((prev) => {
      const existing = prev.find((line) => line.variantId === variantId);
      if (existing) {
        return prev.map((line) =>
          line.variantId === variantId ? { ...line, qty: line.qty + 1 } : line,
        );
      }
      return [...prev, { variantId, qty: 1 }];
    });
  };

  const removeVariant = (variantId) => {
    setCart((prev) => prev.filter((line) => line.variantId !== variantId));
  };

  const handleCheckout = async () => {
    try {
      setError("");
      setPrintOrder(null);
      const payload = {
        order_mode: mode,
        table_no: tableNo || null,
        lines: cart.map((line) => ({ item_variant_id: line.variantId, qty: line.qty })),
      };
      const summary = await createOrder(payload);
      setPendingOrder({
        ...summary,
        order_mode: mode,
        table_no: tableNo,
        lines: detailedCart.map((line) => ({ ...line })),
      });
      setIsPaying(true);
    } catch (err) {
      setError(err.message);
    }
  };

  const handlePayment = async ({ mode: payMode, amount }) => {
    if (!pendingOrder) return;
    try {
      await payOrder(pendingOrder.order_id, {
        payments: [{ mode: payMode, amount }],
      });
      setPrintOrder(pendingOrder);
      setCart([]);
      setPendingOrder(null);
      setIsPaying(false);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="pos-app">
      <Header mode={mode} tableNo={tableNo} total={total} onModeChange={setMode} onTableChange={setTableNo} />
      {error && <div className="banner error">{error}</div>}
      <main>
        <MenuGrid
          categories={menu.categories}
          items={menu.items}
          variants={menu.variants}
          onAdd={addVariant}
        />
        <Cart
          lines={detailedCart}
          total={total}
          onIncrement={(id) => updateQty(id, 1)}
          onDecrement={(id) => updateQty(id, -1)}
          onRemove={removeVariant}
          onCheckout={handleCheckout}
          disabled={isPaying}
        />
      </main>
      <PaymentSheet
        open={isPaying}
        total={pendingOrder ? Number(pendingOrder.total) : total}
        onClose={() => setIsPaying(false)}
        onPay={handlePayment}
      />
      <PrintBill order={printOrder} />
    </div>
  );
}
