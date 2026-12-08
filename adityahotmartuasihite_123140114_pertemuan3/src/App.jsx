import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom';
import { BookProvider } from './context/BookContext';
import Home from './pages/Home/Home';
import Stats from './pages/Stats/Stats';
import './App.css';

/**
 * Komponen utama dengan React Router untuk navigasi multi-halaman
 * dan BookProvider sebagai global state management.
 */
function App() {
  return (
    <BookProvider>
      <BrowserRouter>
        <div className="app-shell">
          <header className="navbar">
            <div className="container navbar-inner">
              <div className="brand">
                <h1>PustakaKu</h1>
                <span>Manajemen Buku Pribadi</span>
              </div>

              <nav className="nav-links" aria-label="Navigasi Utama">
                <NavLink
                  to="/"
                  end
                  className={({ isActive }) => (isActive ? 'nav-item active' : 'nav-item')}
                >
                  Koleksi Buku
                </NavLink>
                <NavLink
                  to="/stats"
                  className={({ isActive }) => (isActive ? 'nav-item active' : 'nav-item')}
                >
                  Statistik
                </NavLink>
              </nav>
            </div>
          </header>

          <main className="container main-container">
            <Routes>
              <Route path="/" element={<Home pageTitle="Kelola Koleksi Buku Pribadi" />} />
              <Route path="/stats" element={<Stats heading="Statistik Koleksi Buku Pribadi" />} />
            </Routes>
          </main>
        </div>
      </BrowserRouter>
    </BookProvider>
  );
}

export default App;