import { useState, useEffect } from 'react';
import axios from 'axios';
import ArenaChart from './components/ArenaChart';
import OrderPanel from './components/OrderPanel';
import type { Candle, Session } from './api/types';
import { Play } from 'lucide-react';

// Configure Axios
const api = axios.create({
  baseURL: 'http://localhost:8001/api'
});

function App() {
  const [session, setSession] = useState<Session | null>(null);
  const [history, setHistory] = useState<Candle[]>([]);
  const [currentPrice, setCurrentPrice] = useState<number>(0);

  // Initial Load - Start a session for demo
  useEffect(() => {
    const initGame = async () => {
      try {
        // 1. Start Session
        const res = await api.post('/session/start', {
          user_id: 1,
          symbol: 'TSLA',
          mode: 'HISTORICAL',
          initial_capital: 100000,
          start_date: '2023-01-01'
        });
        setSession(res.data);

        // 2. Fetch History
        const histRes = await api.get(`/history/TSLA`);
        setHistory(histRes.data.candles);
        if (histRes.data.candles.length > 0) {
          setCurrentPrice(histRes.data.candles[histRes.data.candles.length - 1].close);
        }
      } catch (err) {
        console.error("Failed to init game:", err);
      }
    };

    initGame();
  }, []);

  const handleOrder = async (action: 'BUY' | 'SELL', quantity: number) => {
    if (!session) return;
    try {
      const res = await api.post('/order', {
        session_id: session.session_id,
        action,
        quantity,
        order_type: 'MARKET'
      });
      alert(`Order Executed: ${res.data.message} @ $${res.data.price}`);

      // Update cash locally (simple) - ideally fetch updated session
      // For MVP:
      // setSession(prev => prev ? {...prev, current_cash: prev.current_cash - (res.data.price * quantity)} : null);
    } catch (err) {
      console.error("Order failed:", err);
      alert("Order Failed");
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white p-8">
      <header className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-600">
            AlgoTrade Arena
          </h1>
          <p className="text-gray-400">Master the Algo. Beat the Market.</p>
        </div>
        {session && (
          <div className="flex gap-4">
            <div className="bg-gray-800 px-4 py-2 rounded border border-gray-700">
              <span className="block text-xs text-gray-500">SYMBOL</span>
              <span className="font-mono text-xl">{session.symbol}</span>
            </div>
            <div className="bg-gray-800 px-4 py-2 rounded border border-gray-700">
              <span className="block text-xs text-gray-500">NET WORTH</span>
              <span className="font-mono text-xl text-green-400">${session.total_portfolio_value.toFixed(2)}</span>
            </div>
          </div>
        )}
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
        {/* Main Chart Area */}
        <div className="lg:col-span-3 space-y-4">
          <div className="bg-gray-800 rounded-lg p-1 border border-gray-700">
            {/* Toolbar */}
            <div className="flex items-center gap-2 p-2 border-b border-gray-700 bg-gray-800/50">
              <span className="text-sm font-bold px-2">{session?.symbol || "LOADING..."}</span>
              <div className="h-4 w-px bg-gray-600 mx-2"></div>
              <button className="p-1 hover:bg-gray-700 rounded text-green-400">
                <Play size={16} />
              </button>
              <span className="text-xs text-gray-500 ml-auto mr-2">Simulated Data</span>
            </div>
            <div className="p-4">
              <ArenaChart data={history} />
            </div>
          </div>
        </div>

        {/* Right Panel */}
        <div className="lg:col-span-1">
          <OrderPanel
            onOrder={handleOrder}
            currentPrice={currentPrice}
            cash={session?.current_cash || 0}
          />

          {/* Activity Feed Placeholder */}
          <div className="mt-8 bg-gray-800 rounded-lg p-4 h-64 overflow-y-auto">
            <h3 className="text-sm font-bold text-gray-400 mb-2">Activity Log</h3>
            <div className="space-y-2 text-xs">
              <div className="text-gray-500">[System] Session Started</div>
              {/* Add dynamic logs here */}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
