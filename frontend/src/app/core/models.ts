export interface Product {
  id: number;
  name: string;
  description: string;
  price_cents: number;
}

export interface OrderSummary {
  id: number;
  customer_name: string;
  created_at: string;
  item_count: number;
  total_cents: number;
}

export interface OrderItem {
  product_id: number;
  product_name: string;
  quantity: number;
  unit_price_cents: number;
  line_total_cents: number;
}

export interface OrderDetail {
  id: number;
  customer_name: string;
  created_at: string;
  status: string;
  billing_country: string;
  shipping_country: string;
  discount_percent: number;
  items: OrderItem[];
  subtotal_cents: number;
  discount_cents: number;
  vat_cents: number;
  total_cents: number;
}
