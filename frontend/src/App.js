import React, { useState, useEffect } from 'react';
import Dashboard from './components/Dashboard';
import Header from './components/Header';
import './App.css';

function App() {
  const [isLoaded, setIsLoaded] = useState(false);

  useEffect(() => {
    const timer = setTimeout(() => setIsLoaded(true), 150);
    return () => clearTimeout(timer);
  }, []);

  return (
    <div className={`App ${isLoaded ? 'loaded' : ''}`}>
      <Header />
      <main className="main-content">
        <Dashboard />
      </main>
    </div>
  );
}

export default App;
