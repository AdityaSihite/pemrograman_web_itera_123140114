import PropTypes from 'prop-types';
import './BookList.css';

const STATUS_LABELS = {
  milik: 'Dimiliki',
  baca: 'Sedang Dibaca',
  beli: 'Ingin Dibeli',
};

/**
 * Komponen reusable untuk merender daftar buku beserta tombol Edit dan Hapus.
 */
function BookList({ books, onEdit, onDelete }) {
  if (books.length === 0) {
    return (
      <div className="empty-books card">
        <p>Belum ada buku yang sesuai dengan filter atau daftar masih kosong.</p>
      </div>
    );
  }

  return (
    <div className="book-list">
      {books.map((book) => (
        <article key={book.id} className="book-card card">
          <div className="book-details">
            <span className={`status-badge status-${book.status}`}>
              {STATUS_LABELS[book.status]}
            </span>
            <h3 className="book-title">{book.title}</h3>
            <p className="book-author">Penulis: {book.author}</p>
          </div>

          <div className="book-actions">
            <button
              type="button"
              className="btn-action btn-edit"
              onClick={() => onEdit(book)}
            >
              Edit
            </button>
            <button
              type="button"
              className="btn-action btn-delete"
              onClick={() => onDelete(book.id)}
            >
              Hapus
            </button>
          </div>
        </article>
      ))}
    </div>
  );
}

BookList.propTypes = {
  books: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.string.isRequired,
      title: PropTypes.string.isRequired,
      author: PropTypes.string.isRequired,
      status: PropTypes.oneOf(['milik', 'baca', 'beli']).isRequired,
    })
  ).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};

export default BookList;