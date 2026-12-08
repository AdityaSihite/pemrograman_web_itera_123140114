import PropTypes from 'prop-types';
import './BookFilter.css';

const STATUS_OPTIONS = [
  { value: 'all', label: 'Semua' },
  { value: 'milik', label: 'Dimiliki' },
  { value: 'baca', label: 'Sedang Dibaca' },
  { value: 'beli', label: 'Ingin Dibeli' },
];

/**
 * Komponen reusable untuk pencarian buku (judul/penulis) dan filter status.
 */
function BookFilter({
  searchQuery,
  onSearchChange,
  statusFilter,
  onStatusChange,
  totalDisplayed,
}) {
  return (
    <div className="book-filter card">
      <div className="filter-top">
        <input
          type="text"
          className="search-input"
          placeholder="Cari judul buku atau nama penulis..."
          aria-label="Cari buku"
          value={searchQuery}
          onChange={(e) => onSearchChange(e.target.value)}
        />
        <span className="result-count">Menampilkan {totalDisplayed} buku</span>
      </div>

      <div className="filter-tabs" role="group" aria-label="Filter status buku">
        {STATUS_OPTIONS.map((option) => (
          <button
            key={option.value}
            type="button"
            className={`filter-pill ${statusFilter === option.value ? 'active' : ''}`}
            onClick={() => onStatusChange(option.value)}
          >
            {option.label}
          </button>
        ))}
      </div>
    </div>
  );
}

BookFilter.propTypes = {
  searchQuery: PropTypes.string.isRequired,
  onSearchChange: PropTypes.func.isRequired,
  statusFilter: PropTypes.oneOf(['all', 'milik', 'baca', 'beli']).isRequired,
  onStatusChange: PropTypes.func.isRequired,
  totalDisplayed: PropTypes.number.isRequired,
};

export default BookFilter;