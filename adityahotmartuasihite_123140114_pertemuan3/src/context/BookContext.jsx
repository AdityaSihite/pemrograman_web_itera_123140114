import { createContext, useContext, useState } from 'react';
import PropTypes from 'prop-types';
import { useLocalStorage } from '../hooks/useLocalStorage';

const BookContext = createContext();

/**
 * Global state provider untuk mengelola koleksi buku, filter, pencarian, dan mode edit.
 */
export function BookProvider({ children }) {
  const [books, setBooks] = useLocalStorage('manajemen_buku_pribadi_v1', []);
  const [statusFilter, setStatusFilter] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [editingBook, setEditingBook] = useState(null);

  const addBook = ({ title, author, status }) => {
    const newBook = {
      id: Date.now().toString(),
      title: title.trim(),
      author: author.trim(),
      status,
      createdAt: new Date().toISOString(),
    };
    setBooks((prevBooks) => [newBook, ...prevBooks]);
  };

  const updateBook = (id, { title, author, status }) => {
    setBooks((prevBooks) =>
      prevBooks.map((book) =>
        book.id === id
          ? { ...book, title: title.trim(), author: author.trim(), status }
          : book
      )
    );
    setEditingBook(null);
  };

  const deleteBook = (id) => {
    setBooks((prevBooks) => prevBooks.filter((book) => book.id !== id));
    if (editingBook && editingBook.id === id) {
      setEditingBook(null);
    }
  };

  const startEditBook = (book) => {
    setEditingBook(book);
  };

  const cancelEdit = () => {
    setEditingBook(null);
  };

  const filteredBooks = books.filter((book) => {
    const matchesStatus = statusFilter === 'all' || book.status === statusFilter;
    const query = searchQuery.toLowerCase().trim();
    const matchesSearch =
      query === '' ||
      book.title.toLowerCase().includes(query) ||
      book.author.toLowerCase().includes(query);

    return matchesStatus && matchesSearch;
  });

  return (
    <BookContext.Provider
      value={{
        books,
        filteredBooks,
        statusFilter,
        setStatusFilter,
        searchQuery,
        setSearchQuery,
        editingBook,
        addBook,
        updateBook,
        deleteBook,
        startEditBook,
        cancelEdit,
      }}
    >
      {children}
    </BookContext.Provider>
  );
}

BookProvider.propTypes = {
  children: PropTypes.node.isRequired,
};

export function useBooks() {
  const context = useContext(BookContext);
  if (!context) {
    throw new Error('useBooks harus digunakan di dalam BookProvider');
  }
  return context;
}