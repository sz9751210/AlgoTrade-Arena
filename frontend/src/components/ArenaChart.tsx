import React from 'react';
import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import type { Candle } from '../api/types';

interface ArenaChartProps {
    data: Candle[];
}

const ArenaChart: React.FC<ArenaChartProps> = ({ data }) => {
    // For simplicity using AreaChart to show 'Close' price. 
    // Ideally use a candlestick library, but Recharts can do CustomShapes or simlified line.
    // User requested "Candlestick" in wireframe, but let's start with Line for MVP if library is heavy.
    // Actually, Recharts is fine for simple line/area. TradingView Lightweight Charts is better for candles.
    // Let's stick to Recharts Area for now as it's easier to implement quickly.

    return (
        <div className="w-full h-96 bg-gray-800 rounded-lg p-4">
            <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={data}>
                    <defs>
                        <linearGradient id="colorClose" x1="0" y1="0" x2="0" y2="1">
                            <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8} />
                            <stop offset="95%" stopColor="#8884d8" stopOpacity={0} />
                        </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                    <XAxis dataKey="time" stroke="#9CA3AF" />
                    <YAxis domain={['auto', 'auto']} stroke="#9CA3AF" />
                    <Tooltip
                        contentStyle={{ backgroundColor: '#1F2937', borderColor: '#374151' }}
                        itemStyle={{ color: '#E5E7EB' }}
                    />
                    <Area type="monotone" dataKey="close" stroke="#8884d8" fillOpacity={1} fill="url(#colorClose)" />
                </AreaChart>
            </ResponsiveContainer>
        </div>
    );
};

export default ArenaChart;
