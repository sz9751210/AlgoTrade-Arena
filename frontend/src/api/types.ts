export interface Session {
    session_id: string;
    symbol: string;
    current_cash: number;
    total_portfolio_value: number;
    current_date: string; // YYYY-MM-DD
    status: string;
}

export interface Candle {
    time: string;
    open: number;
    high: number;
    low: number;
    close: number;
    volume: number;
}

export interface OrderResponse {
    transaction_id: string;
    price: number;
    executed_at: string;
    message: string;
}

export interface HistoryResponse {
    symbol: string;
    candles: Candle[];
}
