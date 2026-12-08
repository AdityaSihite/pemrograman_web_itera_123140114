import { useMemo } from 'react';

/**
 * Custom Hook untuk menghitung total dan persentase koleksi buku per status.
 */
export function useBookStats(books) {
  return useMemo(() => {
    const total = books.length;
    const milik = books.filter((book) => book.status === 'milik').length;
    const baca = books.filter((book) => book.status === 'baca').length;
    const beli = books.filter((book) => book.status === 'beli').length;

    const hitungPersen = (jumlah) => (total === 0 ? 0 : Math.round((jumlah / total) * 100));

    return {
      total,
      milik,
      baca,
      beli,
      persentaseMilik: hitungPersen(milik),
      persentaseBaca: hitungPersen(baca),
      persentaseBeli: hitungPersen(beli),
    };
  }, [books]);
}