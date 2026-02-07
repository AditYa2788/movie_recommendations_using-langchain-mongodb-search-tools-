import { useState } from 'react';

function App() {
  const [input, setInput] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const sendMessage = async () => {
    setLoading(true);
    setError("");
    
    try {
      // 1. Send data to your FastAPI Backend
      const res = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: input })
      });

      // Check if response is OK
      if (!res.ok) {
        throw new Error(`Server error: ${res.status}`);
      }

      // 2. Get the answer
      const data = await res.json();
      setResponse(data.response);
    } catch (err) {
      setError(`Failed to get response: ${err.message}`);
      setResponse("");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <input 
        onChange={(e) => setInput(e.target.value)} 
        value={input}
        placeholder="What movies do you like?"
      />
      <button onClick={sendMessage} disabled={loading}>
        {loading ? "Loading..." : "Get Recommendations"}
      </button>
      {error && <p style={{ color: 'red' }}>Error: {error}</p>}
      {response && <p>AI says: {response}</p>}
    </div>
  );
}
export default App;
//cdcd