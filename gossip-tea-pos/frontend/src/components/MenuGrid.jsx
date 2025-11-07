import { useMemo } from "react";

export default function MenuGrid({ categories, items, variants, onAdd }) {
  const variantsByItem = useMemo(() => {
    const map = {};
    variants.forEach((variant) => {
      if (!map[variant.item_id]) {
        map[variant.item_id] = [];
      }
      map[variant.item_id].push(variant);
    });
    return map;
  }, [variants]);

  return (
    <section className="menu-grid">
      {categories.map((category) => {
        const categoryItems = items.filter((item) => item.category_id === category.id && item.is_active);
        if (!categoryItems.length) {
          return null;
        }
        return (
          <div key={category.id} className="category-block">
            <h2>{category.name}</h2>
            <div className="items">
              {categoryItems.map((item) => (
                <div key={item.id} className="item-card">
                  <h3>{item.name}</h3>
                  <div className="variants">
                    {(variantsByItem[item.id] || []).map((variant) => (
                      <button key={variant.id} onClick={() => onAdd(variant.id)}>
                        {variant.name} - Rs. {variant.price_incl}
                      </button>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </div>
        );
      })}
    </section>
  );
}
