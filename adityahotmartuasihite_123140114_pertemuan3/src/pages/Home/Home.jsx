import PropTypes from 'prop-types';
import { useBooks } from '../../context/BookContext';
import { useBookStats } from '../../hooks/useBookStats';
import BookForm from '../../components/BookForm/BookForm';
import BookFilter from '../../components/BookFilter/BookFilter';
import BookList from '../../components/BookList/BookList';
import './Home.css';

/**
 * Halaman utama aplikasi manajemen buku.
 */
function Home({ pageTitle }) {
  const {
    books,
    filteredBooks,
    statusFilter,
    setStatusFilter,
    searchQuery,
    setSearchQuery,
    startEditBook,
    deleteBook,
  } = useBooks();

  const stats = useBookStats(books);

  return (
    <div className="home-page">
      <div className="home-banner">
        <h2>{pageTitle}</h2>
        <p>
          Total Koleksi: <strong>{stats.total}</strong> buku · Dimiliki:{' '}
          <strong>{stats.milik}</strong> · Sedang Dibaca:{' '}
          <strong>{stats.baca}</strong> · Ingin Dibeli:{' '}
          <strong>{stats.beli}</strong>
        </p>
      </div>

      <div className="home-layout">
        <aside className="home-sidebar">
          <BookForm defaultStatus="milik" />
        </aside>

        <section className="home-content">
          <BookFilter
            searchQuery={searchQuery}
            onSearchChange={setSearchQuery}
            statusFilter={statusFilter}
            onStatusChange={setStatusFilter}
            totalDisplayed={filteredBooks.length}
          />
          <BookList
            books={filteredBooks}
            onEdit={startEditBook}
            onDelete={deleteBook}
          />
        </section>
      </div>
    </div>
  );
}

Home.propTypes = {
  pageTitle: PropTypes.string,
};

Home.defaultProps = {
  pageTitle: 'Kelola Koleksi Buku Pribadi',
};

export default Home;