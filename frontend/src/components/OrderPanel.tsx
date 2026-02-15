import React, { useState } from 'react';
import { ArrowUpCircle, ArrowDownCircle } from 'lucide-react';

interface OrderPanelProps {
    onOrder: (action: 'BUY' | 'SELL', quantity: number) => void;
    currentPrice: number;
    cash: number;
}

const OrderPanel: React.FC<OrderPanelProps> = ({ onOrder, currentPrice, cash }) => {
    const [quantity, setQuantity] = useState<number>(1);

    const handleBuy = () => onOrder('BUY', quantity);
    const handleSell = () => onOrder('SELL', quantity);

    return (
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
            <h2 className="text-xl font-bold mb-4 border-b border-gray-700 pb-2">Control Center</h2>

            <div className="mb-4">
                <label className="block text-gray-400 text-sm mb-1">Quantity (Shares)</label>
                <input
                    type="number"
                    value={quantity}
                    onChange={(e) => setQuantity(Number(e.target.value))}
                    className="w-full bg-gray-700 border border-gray-600 rounded p-2 text-white focus:outline-none focus:border-blue-500"
                />
            </div>

            <div className="grid grid-cols-2 gap-4">
                <button
                    onClick={handleBuy}
                    className="flex items-center justify-center gap-2 bg-green-600 hover:bg-green-700 text-white font-bold py-3 px-4 rounded transition-colors"
                >
                    <ArrowUpCircle size={20} />
                    BUY
                </button>
                <button
                    onClick={handleSell}
                    className="flex items-center justify-center gap-2 bg-red-600 hover:bg-red-700 text-white font-bold py-3 px-4 rounded transition-colors"
                >
                    <ArrowDownCircle size={20} />
                    SELL
                </button>
            </div>

            <div className="mt-6 text-sm text-gray-400">
                <div className="flex justify-between mb-1">
                    <span>Cash Available:</span>
                    <span className="text-white font-mono">${cash.toFixed(2)}</span>
                </div>
                <div className="flex justify-between">
                    <span>Est. Cost:</span>
                    <span className="text-white font-mono">${(currentPrice * quantity).toFixed(2)}</span>
                </div>
            </div>
        </div>
    );
};

export default OrderPanel;
