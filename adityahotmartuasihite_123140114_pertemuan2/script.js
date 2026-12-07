// ============================================================================
// Aplikasi Personal Dashboard Mahasiswa ITERA (ES6+ OOP Architecture)
// ============================================================================

const STORAGE_KEY = 'itera_personal_dashboard_tasks_v1';
const WEATHER_API_URL = 'https://api.open-meteo.com/v1/forecast?latitude=-5.36&longitude=105.31&current_weather=true';
const QUOTE_API_URL = 'https://dummyjson.com/quotes/random';
const SAMPLE_TODOS_URL = 'https://jsonplaceholder.typicode.com/todos?_limit=5';

// 1. Class TaskItem untuk memodelkan struktur data setiap item tugas/catatan
class TaskItem {
  constructor({
    id = Date.now(),
    title,
    category = 'Kuliah',
    course = '',
    deadline = '',
    completed = false,
    createdAt = new Date().toISOString()
  }) {
    this.id = id;
    this.title = title;
    this.category = category;
    this.course = course;
    this.deadline = deadline;
    this.completed = completed;
    this.createdAt = createdAt;
  }

  toggleCompleted() {
    return new TaskItem({
      ...this,
      completed: !this.completed
    });
  }

  updateWith({ title, category, course, deadline }) {
    return new TaskItem({
      ...this,
      title,
      category,
      course,
      deadline
    });
  }
}

// 2. Class DashboardApp untuk mengelola state, localStorage, fetch API, dan UI
class DashboardApp {
  constructor() {
    this.tasks = [];
    this.filterStatus = 'all';
    this.filterCategory = 'all';
    this.editingTaskId = null;

    this.cacheDOM();
    this.bindEvents();
    this.init();
  }

  cacheDOM() {
    this.clockEl = document.getElementById('live-clock');
    this.dateEl = document.getElementById('live-date');
    this.weatherContainer = document.getElementById('weather-content');
    this.btnRefreshWeather = document.getElementById('btn-refresh-weather');
    this.quoteContainer = document.getElementById('quote-content');
    this.btnRefreshQuote = document.getElementById('btn-refresh-quote');

    this.taskForm = document.getElementById('task-form');
    this.formHeadingEl = document.getElementById('form-heading');
    this.inputTitle = document.getElementById('task-title');
    this.inputCategory = document.getElementById('task-category');
    this.inputCourse = document.getElementById('task-course');
    this.inputDeadline = document.getElementById('task-deadline');
    this.btnSubmitTask = document.getElementById('btn-submit-task');
    this.btnCancelEdit = document.getElementById('btn-cancel-edit');
    this.formErrorEl = document.getElementById('form-error');

    this.filterStatusEl = document.getElementById('filter-status');
    this.filterCategoryEl = document.getElementById('filter-category');
    this.btnLoadSample = document.getElementById('btn-load-sample');
    this.taskListEl = document.getElementById('task-list');

    this.statTotalEl = document.getElementById('stat-total');
    this.statActiveEl = document.getElementById('stat-active');
    this.statDoneEl = document.getElementById('stat-done');
  }

  bindEvents() {
    this.taskForm.addEventListener('submit', (event) => {
      event.preventDefault();
      this.handleFormSubmit();
    });

    this.btnCancelEdit.addEventListener('click', () => this.resetFormState());

    this.filterStatusEl.addEventListener('change', (event) => {
      this.filterStatus = event.target.value;
      this.renderTasks();
    });

    this.filterCategoryEl.addEventListener('change', (event) => {
      this.filterCategory = event.target.value;
      this.renderTasks();
    });

    this.btnRefreshWeather.addEventListener('click', () => this.fetchWeather());
    this.btnRefreshQuote.addEventListener('click', () => this.fetchQuote());
    this.btnLoadSample.addEventListener('click', () => this.fetchSampleTodos());
  }

  async init() {
    this.startClock();
    this.loadFromStorage();
    this.renderTasks();
    await Promise.all([this.fetchWeather(), this.fetchQuote()]);
  }

  startClock() {
    const updateDateTime = () => {
      const now = new Date();
      this.clockEl.textContent = now.toLocaleTimeString('id-ID', {
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
      });
      this.dateEl.textContent = now.toLocaleDateString('id-ID', {
        weekday: 'long',
        day: 'numeric',
        month: 'long',
        year: 'numeric'
      });
    };

    updateDateTime();
    setInterval(updateDateTime, 1000);
  }

  loadFromStorage() {
    const rawData = localStorage.getItem(STORAGE_KEY);
    if (!rawData) {
      this.tasks = [];
      return;
    }

    try {
      const parsed = JSON.parse(rawData);
      this.tasks = parsed.map((item) => new TaskItem(item));
    } catch (error) {
      console.error('Gagal memuat data localStorage:', error);
      this.tasks = [];
    }
  }

  saveToStorage() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(this.tasks));
  }

  async fetchWeather() {
    this.weatherContainer.innerHTML = `<p class="muted-text">Memuat cuaca ITERA...</p>`;
    try {
      const response = await fetch(WEATHER_API_URL);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const { current_weather: weather } = await response.json();
      const deskripsi = this.interpretWeatherCode(weather.weathercode);

      this.weatherContainer.innerHTML = `
        <div class="weather-main">
          <span class="weather-temp">${weather.temperature}°C</span>
          <div>
            <strong>${deskripsi}</strong>
            <p class="muted-text">Angin ${weather.windspeed} km/j · Kampus ITERA</p>
          </div>
        </div>
      `;
    } catch (error) {
      this.weatherContainer.innerHTML = `<p class="error-text">Gagal memuat cuaca: ${error.message}</p>`;
    }
  }

  interpretWeatherCode(code) {
    if (code === 0) return 'Cerah';
    if ([1, 2, 3].includes(code)) return 'Cerah Berawan';
    if ([45, 48].includes(code)) return 'Berkabut';
    if ([51, 53, 55, 61, 63, 65].includes(code)) return 'Hujan Ringan / Sedang';
    if ([80, 81, 82, 95].includes(code)) return 'Hujan Lebat / Badai';
    return 'Berawan';
  }

  async fetchQuote() {
    this.quoteContainer.innerHTML = `<p class="muted-text">Mengambil kutipan motivasi...</p>`;
    try {
      const response = await fetch(QUOTE_API_URL);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const { quote, author } = await response.json();

      this.quoteContainer.innerHTML = `
        <blockquote class="quote-text">"${quote}"</blockquote>
        <p class="quote-author">— ${author}</p>
      `;
    } catch (error) {
      this.quoteContainer.innerHTML = `<p class="error-text">Gagal memuat kutipan: ${error.message}</p>`;
    }
  }

  async fetchSampleTodos() {
    this.btnLoadSample.disabled = true;
    this.btnLoadSample.textContent = 'Memuat...';
    try {
      const response = await fetch(SAMPLE_TODOS_URL);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const todos = await response.json();

      const importedTasks = todos.map(
        ({ id, title, completed }) =>
          new TaskItem({
            id: Date.now() + id,
            title: title.charAt(0).toUpperCase() + title.slice(1),
            category: 'Kuliah',
            course: 'Simulasi API JSONPlaceholder',
            deadline: '',
            completed
          })
      );

      this.tasks = [...importedTasks, ...this.tasks];
      this.saveToStorage();
      this.renderTasks();
    } catch (error) {
      alert(`Gagal mengambil contoh tugas: ${error.message}`);
    } finally {
      this.btnLoadSample.disabled = false;
      this.btnLoadSample.textContent = '+ Impor Contoh Tugas (API)';
    }
  }

  handleFormSubmit() {
    const title = this.inputTitle.value.trim();
    const category = this.inputCategory.value;
    const course = this.inputCourse.value.trim();
    const deadline = this.inputDeadline.value;

    if (title.length < 3) {
      this.formErrorEl.textContent = 'Judul agenda/tugas minimal 3 karakter.';
      return;
    }

    this.formErrorEl.textContent = '';

    if (this.editingTaskId !== null) {
      this.editTask(this.editingTaskId, { title, category, course, deadline });
    } else {
      this.addTask({ title, category, course, deadline });
    }

    this.resetFormState();
  }

  addTask({ title, category, course, deadline }) {
    const newTask = new TaskItem({ title, category, course, deadline });
    this.tasks = [newTask, ...this.tasks];
    this.saveToStorage();
    this.renderTasks();
  }

  startEditTask(id) {
    const target = this.tasks.find((task) => task.id === id);
    if (!target) return;

    this.editingTaskId = id;
    this.formHeadingEl.textContent = 'Edit Agenda / Tugas';
    this.inputTitle.value = target.title;
    this.inputCategory.value = target.category;
    this.inputCourse.value = target.course;
    this.inputDeadline.value = target.deadline;
    this.btnSubmitTask.textContent = 'Simpan Perubahan';
    this.btnCancelEdit.hidden = false;
    this.inputTitle.focus();
  }

  editTask(id, updatedFields) {
    this.tasks = this.tasks.map((task) =>
      task.id === id ? task.updateWith(updatedFields) : task
    );
    this.saveToStorage();
    this.renderTasks();
  }

  toggleTask(id) {
    this.tasks = this.tasks.map((task) =>
      task.id === id ? task.toggleCompleted() : task
    );
    this.saveToStorage();
    this.renderTasks();
  }

  deleteTask(id) {
    this.tasks = this.tasks.filter((task) => task.id !== id);
    if (this.editingTaskId === id) {
      this.resetFormState();
    }
    this.saveToStorage();
    this.renderTasks();
  }

  resetFormState() {
    this.editingTaskId = null;
    this.taskForm.reset();
    this.formErrorEl.textContent = '';
    this.formHeadingEl.textContent = 'Tambah Agenda / Tugas';
    this.btnSubmitTask.textContent = '+ Tambah ke Dashboard';
    this.btnCancelEdit.hidden = true;
  }

  getFilteredTasks() {
    return this.tasks.filter((task) => {
      const matchStatus =
        this.filterStatus === 'all' ||
        (this.filterStatus === 'active' && !task.completed) ||
        (this.filterStatus === 'completed' && task.completed);
      const matchCategory =
        this.filterCategory === 'all' || task.category === this.filterCategory;
      return matchStatus && matchCategory;
    });
  }

  updateStats() {
    const total = this.tasks.length;
    const done = this.tasks.filter((task) => task.completed).length;
    const active = total - done;

    this.statTotalEl.textContent = total;
    this.statActiveEl.textContent = active;
    this.statDoneEl.textContent = done;
  }

  renderTasks() {
    this.updateStats();
    const filtered = this.getFilteredTasks();

    if (filtered.length === 0) {
      this.taskListEl.innerHTML = `
        <div class="empty-state">
          Belum ada agenda/tugas pada filter ini. Tambahkan tugas baru atau klik tombol impor API.
        </div>
      `;
      return;
    }

    this.taskListEl.innerHTML = filtered
      .map(
        ({ id, title, category, course, deadline, completed }) => `
          <article class="task-card ${completed ? 'is-completed' : ''}">
            <div class="task-info">
              <div class="task-badges">
                <span class="badge badge-${category.toLowerCase()}">${category}</span>
                ${course ? `<span class="meta-tag">${course}</span>` : ''}
                ${deadline ? `<span class="meta-tag">Deadline: ${deadline}</span>` : ''}
              </div>
              <h3 class="task-title">${title}</h3>
            </div>
            <div class="task-actions">
              <button type="button" class="btn-sm btn-check" onclick="app.toggleTask(${id})">
                ${completed ? 'Batal' : 'Selesai'}
              </button>
              <button type="button" class="btn-sm btn-edit" onclick="app.startEditTask(${id})">
                Edit
              </button>
              <button type="button" class="btn-sm btn-del" onclick="app.deleteTask(${id})">
                Hapus
              </button>
            </div>
          </article>
        `
      )
      .join('');
  }
}

// Inisialisasi aplikasi
let app;
document.addEventListener('DOMContentLoaded', () => {
  app = new DashboardApp();
});