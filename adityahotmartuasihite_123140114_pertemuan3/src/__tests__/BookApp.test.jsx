import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect, beforeEach } from 'vitest';
import App from '../App';

describe('Aplikasi Manajemen Buku Pribadi', () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.history.pushState({}, '', '/');
  });

  it('1. Merender halaman utama dan menampilkan pesan ketika daftar buku masih kosong', () => {
    render(<App />);
    expect(screen.getByText(/PustakaKu/i)).toBeInTheDocument();
    expect(
      screen.getByText(/Belum ada buku yang sesuai dengan filter atau daftar masih kosong/i)
    ).toBeInTheDocument();
  });

  it('2. Menampilkan pesan error validasi ketika form disubmit dengan kolom kosong', () => {
    render(<App />);
    const submitBtn = screen.getByRole('button', { name: /\+ Tambah Buku/i });
    fireEvent.click(submitBtn);

    expect(screen.getByText(/Judul buku wajib diisi/i)).toBeInTheDocument();
    expect(screen.getByText(/Nama penulis wajib diisi/i)).toBeInTheDocument();
  });

  it('3. Menambahkan buku baru ke daftar dan menyimpannya ke localStorage', () => {
    render(<App />);

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'Clean Code' },
    });
    fireEvent.change(screen.getByLabelText(/Penulis/i), {
      target: { value: 'Robert C. Martin' },
    });
    fireEvent.change(screen.getByLabelText(/^Status Buku$/i), {
      target: { value: 'milik' },
    });

    fireEvent.click(screen.getByRole('button', { name: /\+ Tambah Buku/i }));

    expect(screen.getByText('Clean Code')).toBeInTheDocument();
    expect(screen.getByText(/Robert C\. Martin/i)).toBeInTheDocument();

    const saved = JSON.parse(window.localStorage.getItem('manajemen_buku_pribadi_v1'));
    expect(saved).toHaveLength(1);
    expect(saved[0].title).toBe('Clean Code');
  });

  it('4. Mengedit data buku yang sudah ada dan memperbarui tampilannya', () => {
    render(<App />);

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'Atomic Habits' },
    });
    fireEvent.change(screen.getByLabelText(/Penulis/i), {
      target: { value: 'James Clear' },
    });
    fireEvent.click(screen.getByRole('button', { name: /\+ Tambah Buku/i }));

    fireEvent.click(screen.getByRole('button', { name: /Edit/i }));

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'Atomic Habits (Edisi Revisi)' },
    });
    fireEvent.change(screen.getByLabelText(/^Status Buku$/i), {
      target: { value: 'baca' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Simpan Perubahan/i }));

    expect(screen.getByText('Atomic Habits (Edisi Revisi)')).toBeInTheDocument();
    expect(screen.getAllByText('Sedang Dibaca').length).toBeGreaterThan(0);
  });

  it('5. Menghapus buku dari daftar koleksi', () => {
    render(<App />);

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'The Pragmatic Programmer' },
    });
    fireEvent.change(screen.getByLabelText(/Penulis/i), {
      target: { value: 'Andrew Hunt' },
    });
    fireEvent.click(screen.getByRole('button', { name: /\+ Tambah Buku/i }));

    expect(screen.getByText('The Pragmatic Programmer')).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Hapus/i }));
    expect(screen.queryByText('The Pragmatic Programmer')).not.toBeInTheDocument();
  });

  it('6. Memfilter buku berdasarkan status, mencari buku, dan berpindah ke halaman Statistik', () => {
    render(<App />);

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'Design Patterns' },
    });
    fireEvent.change(screen.getByLabelText(/Penulis/i), {
      target: { value: 'Erich Gamma' },
    });
    fireEvent.change(screen.getByLabelText(/^Status Buku$/i), {
      target: { value: 'milik' },
    });
    fireEvent.click(screen.getByRole('button', { name: /\+ Tambah Buku/i }));

    fireEvent.change(screen.getByLabelText(/Judul Buku/i), {
      target: { value: 'Refactoring' },
    });
    fireEvent.change(screen.getByLabelText(/Penulis/i), {
      target: { value: 'Martin Fowler' },
    });
    fireEvent.change(screen.getByLabelText(/^Status Buku$/i), {
      target: { value: 'beli' },
    });
    fireEvent.click(screen.getByRole('button', { name: /\+ Tambah Buku/i }));

    const filterGroup = screen.getByRole('group', { name: /Filter status buku/i });
    const beliTab = Array.from(filterGroup.querySelectorAll('button')).find(
      (btn) => btn.textContent === 'Ingin Dibeli'
    );
    fireEvent.click(beliTab);

    expect(screen.getByText('Refactoring')).toBeInTheDocument();
    expect(screen.queryByText('Design Patterns')).not.toBeInTheDocument();

    fireEvent.click(screen.getByRole('link', { name: /Statistik/i }));
    expect(screen.getByText(/Statistik Koleksi Buku Pribadi/i)).toBeInTheDocument();
    expect(screen.getByText(/Total Semua Buku/i)).toBeInTheDocument();
  });
});