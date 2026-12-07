// Kunci penyimpanan untuk localStorage
const STORAGE_KEY = 'mini_pos_keranjang_itera';

// State utama keranjang belanja
let keranjang = [];

// Referensi Elemen DOM
const formBarang = document.getElementById('form-barang');
const inputNama = document.getElementById('nama-barang');
const inputHarga = document.getElementById('harga-satuan');
const inputQty = document.getElementById('qty-barang');

const errorNama = document.getElementById('error-nama');
const errorHarga = document.getElementById('error-harga');
const errorQty = document.getElementById('error-qty');

const tbodyKeranjang = document.getElementById('tbody-keranjang');
const pesanKosong = document.getElementById('pesan-kosong');
const btnReset = document.getElementById('btn-reset');

const inputKodePromo = document.getElementById('kode-promo');
const displayTotal = document.getElementById('display-total');
const labelDiskon = document.getElementById('label-diskon');
const displayDiskon = document.getElementById('display-diskon');
const displayTotalAkhir = document.getElementById('display-total-akhir');

const inputUangBayar = document.getElementById('uang-bayar');
const displayKembalian = document.getElementById('display-kembalian');
const statusPembayaran = document.getElementById('status-pembayaran');

// Format angka ke mata uang Rupiah (IDR)
function formatRupiah(angka) {
  return new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    minimumFractionDigits: 0
  }).format(angka);
}

// Menyimpan state keranjang ke localStorage menggunakan JSON.stringify()
function simpanKeLocalStorage() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(keranjang));
}

// Memuat data keranjang dari localStorage menggunakan JSON.parse()
function muatDariLocalStorage() {
  const dataTersimpan = localStorage.getItem(STORAGE_KEY);
  if (dataTersimpan) {
    try {
      keranjang = JSON.parse(dataTersimpan);
    } catch (error) {
      console.error('Gagal mem-parsing data localStorage:', error);
      keranjang = [];
    }
  }
}

// Reset pesan error validasi form
function bersihkanErrorForm() {
  errorNama.textContent = '';
  errorHarga.textContent = '';
  errorQty.textContent = '';

  inputNama.classList.remove('input-invalid');
  inputHarga.classList.remove('input-invalid');
  inputQty.classList.remove('input-invalid');
}

// 1. Validasi Form Input Barang
function validasiInputBarang(nama, hargaStr, qtyStr) {
  bersihkanErrorForm();
  let isValid = true;

  // Validasi Nama Barang: wajib diisi, minimal 3 karakter
  if (!nama || nama.trim().length < 3) {
    errorNama.textContent = 'Nama barang wajib diisi minimal 3 karakter.';
    inputNama.classList.add('input-invalid');
    isValid = false;
  }

  // Validasi Harga Satuan: angka positif minimal Rp 500
  const harga = Number(hargaStr);
  if (hargaStr.trim() === '' || Number.isNaN(harga) || harga < 500) {
    errorHarga.textContent = 'Harga satuan wajib berupa angka minimal Rp 500.';
    inputHarga.classList.add('input-invalid');
    isValid = false;
  }

  // Validasi Jumlah / Qty: angka bulat minimal 1
  const qty = Number(qtyStr);
  if (qtyStr.trim() === '' || Number.isNaN(qty) || !Number.isInteger(qty) || qty < 1) {
    errorQty.textContent = 'Jumlah (Qty) wajib berupa angka bulat minimal 1.';
    inputQty.classList.add('input-invalid');
    isValid = false;
  }

  return isValid;
}

// 2. Modul Kalkulator & Perhitungan Otomatis
function hitungRingkasanBelanja() {
  // Akumulasi total belanja dari seluruh subtotal
  const totalBelanja = keranjang.reduce((akumulasi, item) => {
    return akumulasi + (item.harga * item.qty);
  }, 0);

  // Cek syarat diskon 10%: Total belanja >= Rp 50.000 atau kode promo HEMAT10
  const kodePromo = inputKodePromo.value.trim().toUpperCase();
  const dapatDiskonOtomatis = totalBelanja >= 50000;
  const dapatDiskonPromo = totalBelanja > 0 && kodePromo === 'HEMAT10';

  let persentaseDiskon = 0;
  let keteranganDiskon = 'Diskon (0%)';

  if (dapatDiskonOtomatis) {
    persentaseDiskon = 0.10;
    keteranganDiskon = 'Diskon 10% (Belanja ≥ Rp 50.000)';
  } else if (dapatDiskonPromo) {
    persentaseDiskon = 0.10;
    keteranganDiskon = 'Diskon 10% (Kode: HEMAT10)';
  }

  const nominalDiskon = Math.round(totalBelanja * persentaseDiskon);
  const totalAkhir = totalBelanja - nominalDiskon;

  // Tampilkan hasil kalkulasi ke UI
  displayTotal.textContent = formatRupiah(totalBelanja);
  labelDiskon.textContent = keteranganDiskon;
  displayDiskon.textContent = `- ${formatRupiah(nominalDiskon)}`;
  displayTotalAkhir.textContent = formatRupiah(totalAkhir);

  // Hitung kembalian berdasarkan totalAkhir terbaru
  hitungKembalian(totalAkhir);
}

// Kalkulator Pembayaran & Kembalian
function hitungKembalian(totalAkhir) {
  const uangBayarStr = inputUangBayar.value.trim();

  if (totalAkhir === 0) {
    displayKembalian.textContent = formatRupiah(0);
    statusPembayaran.textContent = '';
    statusPembayaran.className = 'payment-status';
    return;
  }

  if (uangBayarStr === '') {
    displayKembalian.textContent = formatRupiah(0);
    statusPembayaran.textContent = 'Masukkan nominal uang bayar.';
    statusPembayaran.className = 'payment-status status-kurang';
    return;
  }

  const uangBayar = Number(uangBayarStr);
  const selisih = uangBayar - totalAkhir;

  if (selisih < 0) {
    displayKembalian.textContent = formatRupiah(0);
    statusPembayaran.textContent = `Uang bayar belum mencukupi (kurang ${formatRupiah(Math.abs(selisih))}).`;
    statusPembayaran.className = 'payment-status status-kurang';
  } else {
    displayKembalian.textContent = formatRupiah(selisih);
    statusPembayaran.textContent = 'Pembayaran mencukupi.';
    statusPembayaran.className = 'payment-status status-cukup';
  }
}

// 3. Render Tabel Keranjang Belanja
function renderTabelKeranjang() {
  tbodyKeranjang.innerHTML = '';

  if (keranjang.length === 0) {
    pesanKosong.style.display = 'block';
  } else {
    pesanKosong.style.display = 'none';

    keranjang.forEach((item, index) => {
      const subtotal = item.harga * item.qty;
      const tr = document.createElement('tr');

      tr.innerHTML = `
        <td class="text-center">${index + 1}</td>
        <td>${item.nama}</td>
        <td class="text-right">${formatRupiah(item.harga)}</td>
        <td class="text-center">${item.qty}</td>
        <td class="text-right"><strong>${formatRupiah(subtotal)}</strong></td>
        <td class="text-center">
          <button type="button" class="btn btn-hapus" onclick="hapusItem(${item.id})">
            Hapus
          </button>
        </td>
      `;

      tbodyKeranjang.appendChild(tr);
    });
  }

  hitungRingkasanBelanja();
}

// Hapus satu item berdasarkan ID
function hapusItem(id) {
  keranjang = keranjang.filter((item) => item.id !== id);
  simpanKeLocalStorage();
  renderTabelKeranjang();
}

// Event Listener: Submit Form Tambah Barang
formBarang.addEventListener('submit', function (event) {
  event.preventDefault();

  const nama = inputNama.value;
  const hargaStr = inputHarga.value;
  const qtyStr = inputQty.value;

  // Cegah penambahan jika tidak valid
  if (!validasiInputBarang(nama, hargaStr, qtyStr)) {
    return;
  }

  const itemBaru = {
    id: Date.now(),
    nama: nama.trim(),
    harga: Number(hargaStr),
    qty: Number(qtyStr)
  };

  keranjang.push(itemBaru);
  simpanKeLocalStorage();
  renderTabelKeranjang();

  // Reset form otomatis jika berhasil
  formBarang.reset();
  bersihkanErrorForm();
  inputNama.focus();
});

// Event Listener: Input Kode Promo & Uang Bayar secara Real-Time
inputKodePromo.addEventListener('input', hitungRingkasanBelanja);
inputUangBayar.addEventListener('input', hitungRingkasanBelanja);

// Event Listener: Tombol Transaksi Baru / Reset
btnReset.addEventListener('click', function () {
  keranjang = [];
  localStorage.removeItem(STORAGE_KEY);
  formBarang.reset();
  bersihkanErrorForm();
  inputKodePromo.value = '';
  inputUangBayar.value = '';
  renderTabelKeranjang();
});

// Inisialisasi aplikasi saat halaman pertama kali dimuat
document.addEventListener('DOMContentLoaded', function () {
  muatDariLocalStorage();
  renderTabelKeranjang();
});