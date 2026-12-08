import PropTypes from 'prop-types';
import { Link } from 'react-router-dom';
import { useBooks } from '../../context/BookContext';
import { useBookStats } from '../../hooks/useBookStats';
import './Stats.css';

/**
 * Halaman Statistik Koleksi Buku menggunakan custom hook useBookStats.
 */
function Stats({ heading }) {
  const { books } = useBooks();
  const {
    total,
    milik,
    baca,
    beli,
    persentaseMilik,
    persentaseBaca,
    persentaseBeli,
  } = useBookStats(books);

  return (
    <div className="stats-page">
      <div className="stats-header">
        <h2>{heading}</h2>
        <Link to="/" className="btn-back-home">
          ← Kembali ke Daftar Buku
        </Link>
      </div>

      <div className="stats-cards-grid">
        <div className="stat-box card">
          <span className="stat-title">Total Semua Buku</span>
          <strong className="stat-number">{total}</strong>
          <span className="stat-sub">100% dari koleksi tercatat</span>
        </div>

        <div className="stat-box card border-green">
          <span className="stat-title">Buku Dimiliki</span>
          <strong className="stat-number text-green">{milik}</strong>
          <span className="stat-sub">{persentaseMilik}% dari total buku</span>
        </div>

        <div className="stat-box card border-blue">
          <span className="stat-title">Sedang Dibaca</span>
          <strong className="stat-number text-blue">{baca}</strong>
          <span className="stat-sub">{persentaseBaca}% dari total buku</span>
        </div>

        <div className="stat-box card border-amber">
          <span className="stat-title">Ingin Dibeli (Wishlist)</span>
          <strong className="stat-number text-amber">{beli}</strong>
          <span className="stat-sub">{persentaseBeli}% dari total buku</span>
        </div>
      </div>

      <div className="progress-section card">
        <h3>Distribusi Status Koleksi</h3>

        <div className="progress-item">
          <div className="progress-label">
            <span>Dimiliki ({milik})</span>
            <span>{persentaseMilik}%</span>
          </div>
          <div className="progress-track">
            <div
              className="progress-fill fill-green"
              style={{ width: `${persentaseMilik}%` }}
            />
          </div>
        </div>

        <div className="progress-item">
          <div className="progress-label">
            <span>Sedang Dibaca ({baca})</span>
            <span>{persentaseBaca}%</span>
          </div>
          <div className="progress-track">
            <div
              className="progress-fill fill-blue"
              style={{ width: `${persentaseBaca}%` }}
            />
          </div>
        </div>

        <div className="progress-item">
          <div className="progress-label">
            <span>Ingin Dibeli ({beli})</span>
            <span>{persentaseBeli}%</span>
          </div>
          <div className="progress-track">
            <div
              className="progress-fill fill-amber"
              style={{ width: `${persentaseBeli}%` }}
            />
          </div>
        </div>
      </div>
    </div>
  );
}

Stats.propTypes = {
  heading: PropTypes.string,
};

Stats.defaultProps = {
  heading: 'Statistik Koleksi Buku Pribadi',
};

export default Stats;