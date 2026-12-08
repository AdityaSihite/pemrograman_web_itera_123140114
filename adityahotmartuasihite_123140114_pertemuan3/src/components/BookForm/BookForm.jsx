import { useState, useEffect } from 'react';
import PropTypes from 'prop-types';
import { useBooks } from '../../context/BookContext';
import './BookForm.css';

/**
 * Komponen Form tambah/edit buku dengan validasi kolom wajib isi dan feedback error.
 */
function BookForm({ defaultStatus }) {
  const { addBook, updateBook, editingBook, cancelEdit } = useBooks();

  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [status, setStatus] = useState(defaultStatus);
  const [errors, setErrors] = useState({});

  useEffect(() => {
    if (editingBook) {
      setTitle(editingBook.title);
      setAuthor(editingBook.author);
      setStatus(editingBook.status);
      setErrors({});
    } else {
      setTitle('');
      setAuthor('');
      setStatus(defaultStatus);
      setErrors({});
    }
  }, [editingBook, defaultStatus]);

  const validateForm = () => {
    const newErrors = {};
    if (!title.trim()) {
      newErrors.title = 'Judul buku wajib diisi.';
    }
    if (!author.trim()) {
      newErrors.author = 'Nama penulis wajib diisi.';
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!validateForm()) return;

    if (editingBook) {
      updateBook(editingBook.id, { title, author, status });
    } else {
      addBook({ title, author, status });
    }

    setTitle('');
    setAuthor('');
    setStatus(defaultStatus);
    setErrors({});
  };

  return (
    <form className="book-form card" onSubmit={handleSubmit} noValidate>
      <h2>{editingBook ? 'Edit Data Buku' : 'Tambah Buku Baru'}</h2>

      <div className="form-group">
        <label htmlFor="book-title">Judul Buku</label>
        <input
          id="book-title"
          type="text"
          placeholder="Masukkan judul buku..."
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          className={errors.title ? 'input-error' : ''}
        />
        {errors.title && (
          <span className="error-feedback" role="alert">
            {errors.title}
          </span>
        )}
      </div>

      <div className="form-group">
        <label htmlFor="book-author">Penulis</label>
        <input
          id="book-author"
          type="text"
          placeholder="Masukkan nama penulis..."
          value={author}
          onChange={(e) => setAuthor(e.target.value)}
          className={errors.author ? 'input-error' : ''}
        />
        {errors.author && (
          <span className="error-feedback" role="alert">
            {errors.author}
          </span>
        )}
      </div>

      <div className="form-group">
        <label htmlFor="book-status">Status Buku</label>
        <select
          id="book-status"
          value={status}
          onChange={(e) => setStatus(e.target.value)}
        >
          <option value="milik">Dimiliki</option>
          <option value="baca">Sedang Dibaca</option>
          <option value="beli">Ingin Dibeli</option>
        </select>
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          {editingBook ? 'Simpan Perubahan' : '+ Tambah Buku'}
        </button>
        {editingBook && (
          <button
            type="button"
            className="btn btn-secondary"
            onClick={cancelEdit}
          >
            Batal
          </button>
        )}
      </div>
    </form>
  );
}

BookForm.propTypes = {
  defaultStatus: PropTypes.oneOf(['milik', 'baca', 'beli']),
};

BookForm.defaultProps = {
  defaultStatus: 'milik',
};

export default BookForm;