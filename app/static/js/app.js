/**
 * S.K Repair — Main JavaScript File
 * Sections:
 *  1. Base / Navbar
 *  2. Shared utilities + Sorting & Binary Search Algorithms
 *  3. Home Page — price calculator
 *  4. Booking Page
 *  5. Tracking Page
 *  6. Services Page — price table + estimator (FIXED)
 *  7. Pickup & Drop Page
 *  8. Admin Page
 */

/* ══════════════════════════════════════════════════════════════
   1. BASE — Navbar (runs on every page)
══════════════════════════════════════════════════════════════ */
(function initNavbar() {
  const ham = document.getElementById('hamburger');
  const nav = document.getElementById('navLinks');
  if (ham && nav) {
    ham.addEventListener('click', () => nav.classList.toggle('open'));
  }
  document.querySelectorAll('.nav-links a').forEach(link => {
    if (link.href === location.href) link.classList.add('active');
  });
})();


/* ══════════════════════════════════════════════════════════════
   2. SHARED — API helpers + Algorithms
══════════════════════════════════════════════════════════════ */

/** Show alert inside element by id */
function showAlert(containerId, msg, type = 'danger') {
  const el = document.getElementById(containerId);
  if (el) el.innerHTML = `<div class="alert alert-${type}">${type === 'danger' ? '❌' : type === 'success' ? '✅' : 'ℹ️'} ${msg}</div>`;
}

/** Populate a <select> with options (string array or object array) */
function populateSelect(sel, items, valueKey, labelKey) {
  items.forEach(item => {
    const val = valueKey ? item[valueKey] : item;
    const lbl = labelKey ? item[labelKey] : item;
    sel.innerHTML += `<option value="${val}">${lbl}</option>`;
  });
}

/* ─── STATIC FALLBACK DATA (used when DB/API is offline) ─────
   Yeh data tab use hota hai jab internet ya Supabase nahi hota.
   ─────────────────────────────────────────────────────────── */
const FALLBACK_BRANDS = [
  "Apple", "iQOO", "Motorola", "Nokia", "OnePlus", "Oppo", "Poco", "Realme", "Redmi", "Samsung", "Vivo"
];

const FALLBACK_SERVICES = [
  { id: 1, name: "Screen Replacement" },
  { id: 2, name: "Battery Replacement" },
  { id: 3, name: "Charging Port Repair" },
  { id: 4, name: "Water Damage Repair" },
  { id: 5, name: "Software Fixing" }
];

const FALLBACK_MODELS = {
  "Samsung": ["Galaxy A05", "Galaxy A05s", "Galaxy A14", "Galaxy A15", "Galaxy A24", "Galaxy A25", "Galaxy A34", "Galaxy A35", "Galaxy A54", "Galaxy A55", "Galaxy F14", "Galaxy F15", "Galaxy F34", "Galaxy F54", "Galaxy F55", "Galaxy M13", "Galaxy M14", "Galaxy M33", "Galaxy M34", "Galaxy M54", "Galaxy M55", "Galaxy S20", "Galaxy S21", "Galaxy S22", "Galaxy S23", "Galaxy S23+", "Galaxy S23 Ultra", "Galaxy S24", "Galaxy S24+", "Galaxy S24 Ultra"],
  "Vivo": ["T1", "T1 Pro", "T2", "T2 Pro", "T3", "T3 Pro", "V23", "V23 Pro", "V25", "V25 Pro", "V27", "V27 Pro", "V29", "V29 Pro", "V30", "V30 Pro", "Y15s", "Y16", "Y22", "Y36", "Y56", "Y78", "Y100", "Y200"],
  "Realme": ["Narzo 50", "Narzo 50 Pro", "Narzo 60", "Narzo 60 Pro", "Narzo 70", "Narzo 70 Pro", "Realme 10", "Realme 10 Pro", "Realme 10 Pro+", "Realme 11", "Realme 11 Pro", "Realme 11 Pro+", "Realme 12", "Realme 12 Pro", "Realme 12 Pro+", "Realme C30", "Realme C33", "Realme C35", "Realme C51", "Realme C53", "Realme C55", "Realme C63", "Realme C65", "Realme C67"],
  "Redmi": ["Note 10", "Note 10 Pro", "Note 11", "Note 11 Pro", "Note 12", "Note 12 Pro", "Note 12 Pro+", "Note 13", "Note 13 Pro", "Note 13 Pro+ 5G", "Redmi 9", "Redmi 10A", "Redmi 10C", "Redmi 11A", "Redmi 12", "Redmi 12C", "Redmi 13C", "Redmi A2", "Redmi A2+", "Redmi A3"],
  "Oppo": ["A18", "A38", "A57", "A58", "A78", "A79", "F21 Pro", "F23", "F25 Pro", "Reno 8", "Reno 8 Pro", "Reno 10", "Reno 10 Pro", "Reno 10 Pro+", "Reno 11", "Reno 11 Pro"],
  "OnePlus": ["9", "9 Pro", "10 Pro", "10T", "11", "11 Pro", "12", "12 Pro", "Nord CE 3 Lite", "Nord CE 3", "Nord 2T", "Nord 3"],
  "Apple": ["iPhone SE (3rd Gen)", "iPhone XR", "iPhone XS Max", "iPhone 11", "iPhone 11 Pro", "iPhone 11 Pro Max", "iPhone 12", "iPhone 12 Pro", "iPhone 12 Pro Max", "iPhone 13", "iPhone 13 Mini", "iPhone 13 Pro", "iPhone 13 Pro Max", "iPhone 14", "iPhone 14 Plus", "iPhone 14 Pro", "iPhone 14 Pro Max", "iPhone 15", "iPhone 15 Plus", "iPhone 15 Pro", "iPhone 15 Pro Max"],
  "Poco": ["C55", "C65", "M6", "M6 Pro", "X5", "X5 Pro", "X6", "X6 Pro"],
  "iQOO": ["Z7", "Z7 Pro", "Z9", "Z9 Pro", "Neo 9", "Neo 9 Pro", "12", "12 Pro"],
  "Motorola": ["E13", "G04", "G14", "G24", "G34", "G54", "G73", "G84", "Edge 30", "Edge 30 Pro", "Edge 40", "Edge 40 Pro"],
  "Nokia": ["105", "110", "C12", "C22", "C32", "G21", "G42"]
};

/** Load brands — tries API first, falls back to static data */
async function loadBrandsInto(selId) {
  const sel = document.getElementById(selId);
  if (!sel) return FALLBACK_BRANDS;
  try {
    const res = await fetch('/api/pricing/brands', { signal: AbortSignal.timeout(5000) });
    if (!res.ok) throw new Error('API error');
    const brands = await res.json();
    populateSelect(sel, brands);
    return brands;
  } catch (e) {
    // Fallback to static data
    populateSelect(sel, FALLBACK_BRANDS);
    return FALLBACK_BRANDS;
  }
}

/** Load services — tries API first, falls back to static data */
async function loadServicesInto(...selIds) {
  let services;
  try {
    const res = await fetch('/api/pricing/services', { signal: AbortSignal.timeout(5000) });
    if (!res.ok) throw new Error('API error');
    services = await res.json();
  } catch (e) {
    services = FALLBACK_SERVICES;
  }
  selIds.forEach(id => {
    const sel = document.getElementById(id);
    if (!sel) return;
    services.forEach(s => { sel.innerHTML += `<option value="${s.id}">${s.name}</option>`; });
  });
  return services;
}

/** Load models for a brand — tries API first, falls back to static data */
async function loadModelsInto(brand, selId) {
  const sel = document.getElementById(selId);
  if (!sel) return;
  sel.innerHTML = '<option value="">-- Select Model --</option>';
  sel.disabled = !brand;
  if (!brand) return;

  let models;
  try {
    const res = await fetch(`/api/pricing/models/${encodeURIComponent(brand)}`, { signal: AbortSignal.timeout(5000) });
    if (!res.ok) throw new Error('API error');
    models = await res.json();
  } catch (e) {
    // Fallback to static model list
    models = FALLBACK_MODELS[brand] || [];
  }

  // Sort models alphabetically — Insertion Sort
  const sorted = insertionSort([...models], (a, b) => a.localeCompare(b));
  populateSelect(sel, sorted);
  sel.disabled = false;
}

/** Fetch price estimate — tries API, returns null if offline */
async function fetchEstimate(brand, model, serviceId) {
  try {
    const res = await fetch(`/api/pricing/estimate?brand=${encodeURIComponent(brand)}&model=${encodeURIComponent(model)}&service_id=${serviceId}`, { signal: AbortSignal.timeout(5000) });
    if (!res.ok) return null;
    return await res.json();
  } catch (e) {
    return null; // DB offline — no estimate available
  }
}

/* ─────────────────────────────────────────────────────────────
   ALGORITHMS
   ─────────────────────────────────────────────────────────────

   1. Quick Sort     — price table sort karne ke liye (fast, avg O(n log n))
   2. Insertion Sort — small arrays ke liye (dropdown models sort)
   3. Binary Search  — job number / booking dhundne ke liye (O(log n))
   ───────────────────────────────────────────────────────────── */

/**
 * QUICK SORT
 * Array of objects ko kisi bhi key pe sort karo.
 * @param {Array}    arr       - sort karne wala array
 * @param {Function} compareFn - (a, b) => number  (-ve = a pehle)
 * @returns {Array} sorted array (new copy)
 */
function quickSort(arr, compareFn) {
  if (arr.length <= 1) return arr;

  const pivot = arr[Math.floor(arr.length / 2)];
  const left = arr.filter((x, i) => i !== Math.floor(arr.length / 2) && compareFn(x, pivot) <= 0);
  const right = arr.filter((x, i) => i !== Math.floor(arr.length / 2) && compareFn(x, pivot) > 0);

  return [...quickSort(left, compareFn), pivot, ...quickSort(right, compareFn)];
}

/**
 * INSERTION SORT
 * Chhote arrays ke liye (dropdown options etc.)
 * @param {Array}    arr
 * @param {Function} compareFn
 * @returns {Array} sorted array (in-place + returns)
 */
function insertionSort(arr, compareFn) {
  for (let i = 1; i < arr.length; i++) {
    const key = arr[i];
    let j = i - 1;
    while (j >= 0 && compareFn(arr[j], key) > 0) {
      arr[j + 1] = arr[j];
      j--;
    }
    arr[j + 1] = key;
  }
  return arr;
}

/**
 * BINARY SEARCH
 * Sorted array mein koi bhi item dhundho — O(log n)
 * @param {Array}    sortedArr  - already sorted array
 * @param {*}        target     - dhundna hai kya
 * @param {Function} keyFn      - item se comparable value nikalo
 * @returns {number} index (found) ya -1 (not found)
 */
function binarySearch(sortedArr, target, keyFn) {
  let low = 0;
  let high = sortedArr.length - 1;

  while (low <= high) {
    const mid = Math.floor((low + high) / 2);
    const midVal = keyFn(sortedArr[mid]);

    if (midVal === target) return mid;
    else if (midVal < target) low = mid + 1;
    else high = mid - 1;
  }
  return -1;
}

/**
 * PREFIX SEARCH (Binary Search variant)
 * "Sam" type karo → "Samsung" match karo
 * @param {Array}  sortedArr
 * @param {string} prefix
 * @param {Function} keyFn
 * @returns {Array} matching items
 */
function binarySearchPrefix(sortedArr, prefix, keyFn) {
  if (!prefix) return sortedArr;
  const p = prefix.toLowerCase();
  return sortedArr.filter(item => keyFn(item).toLowerCase().startsWith(p));
}


/* ══════════════════════════════════════════════════════════════
   3. HOME PAGE — Quick price calculator
══════════════════════════════════════════════════════════════ */
(function initHomePage() {
  if (!document.getElementById('homeBrand')) return;
  loadBrandsInto('homeBrand');
  loadServicesInto('homeService');
})();

function loadHomeModels() {
  const brand = document.getElementById('homeBrand').value;
  loadModelsInto(brand, 'homeModel');
}

async function getHomeEstimate() {
  const brand = document.getElementById('homeBrand').value;
  const model = document.getElementById('homeModel').value;
  const service = document.getElementById('homeService').value;
  if (!brand || !model || !service) { alert('Please select all fields.'); return; }
  const data = await fetchEstimate(brand, model, service);
  if (!data) { alert('No estimate found. Please contact us for a quote.'); return; }
  document.getElementById('homePrice').textContent = data.estimate_text;
  document.getElementById('homeResult').classList.remove('hidden');
}


/* ══════════════════════════════════════════════════════════════
   4. BOOKING PAGE
══════════════════════════════════════════════════════════════ */
(function initBookingPage() {
  const form = document.getElementById('bookingForm');
  if (!form) return;

  const prefDate = document.getElementById('prefDate');
  if (prefDate) prefDate.min = new Date().toISOString().split('T')[0];

  loadBrandsInto('brand');
  loadServicesInto('service');

  const modelSel = document.getElementById('model');
  if (modelSel) modelSel.addEventListener('change', updateBookingEstimate);

  form.addEventListener('submit', handleBookingSubmit);
})();

function loadModels() {
  const brand = document.getElementById('brand').value;
  loadModelsInto(brand, 'model');
}

async function updateEstimate() { await updateBookingEstimate(); }

async function updateBookingEstimate() {
  const brand = document.getElementById('brand').value;
  const model = document.getElementById('model').value;
  const service = document.getElementById('service').value;
  const box = document.getElementById('estimateBox');
  if (!box) return;
  if (!brand || !model || !service) { box.classList.add('hidden'); return; }
  const data = await fetchEstimate(brand, model, service);
  if (data) {
    document.getElementById('estimateText').textContent = data.estimate_text;
    box.classList.remove('hidden');
  } else {
    box.classList.add('hidden');
  }
}

function toggleAddress() {
  const type = document.querySelector('input[name="bookingType"]:checked')?.value;
  const box = document.getElementById('addressBox');
  if (box) box.classList.toggle('hidden', type !== 'pickup');
}

async function handleBookingSubmit(e) {
  e.preventDefault();
  const name = document.getElementById('name').value.trim();
  const phone = document.getElementById('phone').value.trim();
  const brand = document.getElementById('brand').value;
  const model = document.getElementById('model').value;
  const service = document.getElementById('service').value;
  const btype = document.querySelector('input[name="bookingType"]:checked')?.value;
  const pickup = document.getElementById('pickupAddr').value.trim();

  if (!name || !phone) return showAlert('bookingAlert', 'Name and phone are required.');
  if (!brand || !model) return showAlert('bookingAlert', 'Please select phone brand and model.');
  if (!service) return showAlert('bookingAlert', 'Please select a service.');
  if (btype === 'pickup' && !pickup) return showAlert('bookingAlert', 'Please provide your address for pickup.');

  const payload = {
    name, phone,
    email: document.getElementById('email').value,
    address: document.getElementById('address').value,
    service_id: parseInt(service),
    phone_brand: brand,
    phone_model: model,
    issue_detail: document.getElementById('issue').value,
    booking_type: btype,
    pickup_address: btype === 'pickup' ? pickup : null,
    preferred_date: document.getElementById('prefDate').value,
    preferred_time: document.getElementById('prefTime').value,
    advance_amount: parseFloat(document.getElementById('advance').value) || 0
  };

  const btn = e.submitter;
  btn.disabled = true; btn.textContent = '⏳ Processing...';

  try {
    const res = await fetch('/api/booking/create', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (!res.ok) { showAlert('bookingAlert', data.detail || 'Booking failed.'); return; }

    document.getElementById('bookingForm').classList.add('hidden');
    document.getElementById('confirmCard').classList.remove('hidden');
    document.getElementById('confirmJobNum').textContent = data.job_number;
    document.getElementById('bookingAlert').innerHTML = '';
    document.getElementById('trackBtn').href = `/tracking?job=${data.job_number}`;

    if (payload.advance_amount > 0) {
      const qrRes = await fetch('/api/qr/generate', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ job_number: data.job_number, amount: payload.advance_amount, description: 'Repair Advance' })
      });
      if (qrRes.ok) {
        const qrData = await qrRes.json();
        document.getElementById('qrSection').classList.remove('hidden');
        document.getElementById('qrImage').src = qrData.data_uri;
        document.getElementById('qrUpiId').textContent = qrData.upi_id;
      }
    }
  } catch (err) {
    showAlert('bookingAlert', 'Network error. Please try again.');
  } finally {
    btn.disabled = false; btn.textContent = '✅ Confirm Booking';
  }
}

function newBooking() {
  const form = document.getElementById('bookingForm');
  if (!form) return;
  form.reset();
  form.classList.remove('hidden');
  document.getElementById('confirmCard').classList.add('hidden');
  document.getElementById('estimateBox').classList.add('hidden');
  document.getElementById('bookingAlert').innerHTML = '';
}


/* ══════════════════════════════════════════════════════════════
   5. TRACKING PAGE
══════════════════════════════════════════════════════════════ */
const STAGE_ICONS = { 'Pending': '⏳', 'Repairing': '🔧', 'Testing': '🧪', 'Ready for Pickup': '✅' };
const STAGE_LIST = ['Pending', 'Repairing', 'Testing', 'Ready for Pickup'];
const BADGE_CLASS = {
  'Pending': 'badge-pending', 'Repairing': 'badge-repair',
  'Testing': 'badge-testing', 'Ready for Pickup': 'badge-ready', 'Completed': 'badge-done'
};

(function initTrackingPage() {
  if (!document.getElementById('jobInput')) return;
  window.addEventListener('load', () => {
    const job = new URLSearchParams(location.search).get('job');
    if (job) { document.getElementById('jobInput').value = job; trackRepair(); }
  });
})();

async function trackRepair() {
  const job = document.getElementById('jobInput').value.trim();
  if (!job) { showTrackAlert('Please enter a job number.', 'danger'); return; }
  showAlert('trackAlert', 'Fetching repair status...', 'info');
  document.getElementById('trackResult').classList.add('hidden');
  try {
    const res = await fetch(`/api/tracking/${encodeURIComponent(job)}`);
    const data = await res.json();
    if (!res.ok) { showTrackAlert(data.detail || 'Not found.', 'danger'); return; }
    document.getElementById('trackAlert').innerHTML = '';
    renderTracking(data);
  } catch (err) { showTrackAlert('Network error. Please try again.', 'danger'); }
}

function renderTracking(d) {
  document.getElementById('resJobNum').textContent = d.job_number;
  document.getElementById('resCustomer').textContent = d.customer_name;
  document.getElementById('resDevice').textContent = d.device;
  document.getElementById('resService').textContent = d.service;
  document.getElementById('resType').textContent = d.booking_type || 'walkin';
  document.getElementById('resDate').textContent = new Date(d.created_at).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' });
  document.getElementById('resAdvance').textContent = '—';

  const badge = document.getElementById('resBadge');
  badge.textContent = d.current_status;
  badge.className = 'badge ' + (BADGE_CLASS[d.current_status] || 'badge-pending');

  const stepsEl = document.getElementById('progressSteps');
  const fillEl = document.getElementById('progressFill');
  stepsEl.innerHTML = '';
  stepsEl.appendChild(fillEl);

  const idx = d.current_stage_index;
  STAGE_LIST.forEach((stage, i) => {
    const div = document.createElement('div');
    div.className = `p-step${i < idx ? ' done' : ''}${i === idx ? ' active' : ''}`;
    div.innerHTML = `<div class="dot">${i < idx ? '✓' : STAGE_ICONS[stage] || i + 1}</div><div class="label">${stage}</div>`;
    stepsEl.appendChild(div);
  });
  fillEl.style.width = (idx === 0 ? 0 : (idx / (STAGE_LIST.length - 1)) * 100) + '%';

  const tl = document.getElementById('timeline');
  tl.innerHTML = '';
  if (d.logs && d.logs.length) {
    [...d.logs].reverse().forEach(log => {
      const dt = new Date(log.logged_at).toLocaleString('en-IN');
      tl.innerHTML += `<div class="timeline-item"><div class="timeline-dot"></div>
        <div class="timeline-content"><h4>${log.stage}</h4>
        <p>${log.notes || ''} &nbsp;·&nbsp; ${dt}</p></div></div>`;
    });
  } else { tl.innerHTML = '<p style="color:var(--text-lt)">No updates yet.</p>'; }

  document.getElementById('trackResult').classList.remove('hidden');
}

function showTrackAlert(msg, type) { showAlert('trackAlert', msg, type); }


/* ══════════════════════════════════════════════════════════════
   6. SERVICES PAGE — Price table + estimator (FIXED + ALGORITHMS)
══════════════════════════════════════════════════════════════ */

let allPrices = [];   // full price list from API
let sortField = 'brand';  // current sort column
let sortAscending = true;     // current sort direction

(function initServicesPage() {
  if (!document.getElementById('calcBrand')) return; // not on services page

  // ── Load brands into estimator ──────────────────
  loadBrandsInto('calcBrand');

  // ── Load services into estimator + filter ───────
  fetch('/api/pricing/services').then(r => r.json()).then(services => {
    const calcSel = document.getElementById('calcService');
    const filterSel = document.getElementById('filterService');
    services.forEach(s => {
      if (calcSel) calcSel.innerHTML += `<option value="${s.id}">${s.name}</option>`;
      if (filterSel) filterSel.innerHTML += `<option value="${s.name}">${s.name}</option>`;
    });
  });

  // ── Load full price table ────────────────────────
  fetch('/api/pricing/all').then(r => r.json()).then(data => {
    // Sort by brand + model by default using Quick Sort
    allPrices = quickSort(data, (a, b) => {
      const brandCmp = a.brand.localeCompare(b.brand);
      if (brandCmp !== 0) return brandCmp;
      return a.model.localeCompare(b.model);
    });
    renderTable(allPrices);
  });

  // ── Add sort headers ─────────────────────────────
  addSortHeaders();

  // ── Live search box ──────────────────────────────
  const searchBox = document.getElementById('priceSearch');
  if (searchBox) searchBox.addEventListener('input', filterTable);
})();

/** Add clickable sort indicators to table headers */
function addSortHeaders() {
  const thead = document.querySelector('#priceTable thead tr');
  if (!thead) return;
  const fields = ['brand', 'model', 'service', 'min_price', 'max_price'];
  thead.querySelectorAll('th').forEach((th, i) => {
    if (i >= fields.length) return;
    const field = fields[i];
    th.style.cursor = 'pointer';
    th.style.userSelect = 'none';
    th.title = `Click to sort by ${th.textContent}`;
    th.innerHTML += ` <span class="sort-icon" id="sort-${field}" style="font-size:.75rem;opacity:.5">↕</span>`;
    th.addEventListener('click', () => sortTable(field));
  });
}

/** Sort price table by column using Quick Sort */
function sortTable(field) {
  // Toggle direction if same field
  if (sortField === field) {
    sortAscending = !sortAscending;
  } else {
    sortField = field;
    sortAscending = true;
  }

  // Update sort icons
  document.querySelectorAll('.sort-icon').forEach(el => { el.textContent = '↕'; el.style.opacity = '.5'; });
  const icon = document.getElementById(`sort-${field}`);
  if (icon) { icon.textContent = sortAscending ? '↑' : '↓'; icon.style.opacity = '1'; }

  // Quick Sort
  const compareFn = (a, b) => {
    let aVal = a[field];
    let bVal = b[field];
    // Numeric fields
    if (field === 'min_price' || field === 'max_price') {
      return sortAscending ? aVal - bVal : bVal - aVal;
    }
    // String fields
    const cmp = String(aVal).localeCompare(String(bVal));
    return sortAscending ? cmp : -cmp;
  };

  const filtered = getFilteredPrices();
  const sorted = quickSort(filtered, compareFn);
  renderTable(sorted);
}

/** Filter + search using Binary Search prefix match */
function filterTable() {
  renderTable(getFilteredPrices());
}

function getFilteredPrices() {
  const brand = (document.getElementById('filterBrand') || {}).value || '';
  const service = (document.getElementById('filterService') || {}).value || '';
  const searchRaw = (document.getElementById('priceSearch') || {}).value || '';
  const q = searchRaw.toLowerCase().trim();

  // Step 1: filter by brand + service
  let filtered = allPrices.filter(r =>
    (!brand || r.brand === brand) &&
    (!service || r.service === service)
  );

  // Step 2: if search query exists, use Binary Search prefix on brand-sorted array
  if (q) {
    // Sort filtered by brand for binary search
    const sortedForSearch = quickSort([...filtered], (a, b) => a.brand.localeCompare(b.brand));
    // Binary search prefix: find items where brand or model starts with query
    const byBrand = binarySearchPrefix(sortedForSearch, q, r => r.brand);
    const byModel = filtered.filter(r => r.model.toLowerCase().includes(q));
    // Union (deduplicate by reference)
    const seen = new Set();
    filtered = [...byBrand, ...byModel].filter(r => {
      const key = `${r.brand}-${r.model}-${r.service}`;
      if (seen.has(key)) return false;
      seen.add(key); return true;
    });
  }

  return filtered;
}

function renderTable(data) {
  const body = document.getElementById('priceBody');
  if (!body) return;
  body.innerHTML = data.length
    ? data.map(r => `<tr>
        <td><strong>${r.brand}</strong></td>
        <td>${r.model}</td>
        <td>${r.service}</td>
        <td style="color:var(--success);font-weight:600">₹${r.min_price.toLocaleString('en-IN')}</td>
        <td style="color:var(--danger);font-weight:600">₹${r.max_price.toLocaleString('en-IN')}</td>
      </tr>`).join('')
    : '<tr><td colspan="5" style="text-align:center;color:var(--text-lt);padding:32px">No results found</td></tr>';
}

/* ── Services page estimator ── */
function loadCalcModels() {
  const brand = document.getElementById('calcBrand').value;
  // Reset
  const calcModel = document.getElementById('calcModel');
  if (calcModel) {
    calcModel.innerHTML = '<option value="">-- Select Model --</option>';
    calcModel.disabled = true;
  }
  document.getElementById('calcResult').classList.add('hidden');
  document.getElementById('calcNotFound').classList.add('hidden');
  if (!brand) return;
  // Load models (sorted via loadModelsInto which uses Insertion Sort)
  loadModelsInto(brand, 'calcModel');
}

async function calcEstimate() {
  const brand = document.getElementById('calcBrand').value;
  const model = document.getElementById('calcModel').value;
  const service = document.getElementById('calcService').value;
  document.getElementById('calcResult').classList.add('hidden');
  document.getElementById('calcNotFound').classList.add('hidden');
  if (!brand || !model || !service) return;

  const data = await fetchEstimate(brand, model, service);
  if (data) {
    document.getElementById('calcPrice').textContent = data.estimate_text;
    document.getElementById('calcResult').classList.remove('hidden');
  } else {
    document.getElementById('calcNotFound').classList.remove('hidden');
  }
}


/* ══════════════════════════════════════════════════════════════
   7. PICKUP & DROP PAGE
══════════════════════════════════════════════════════════════ */
(function initPickupDropPage() {
  const form = document.getElementById('pdForm');
  if (!form) return;
  form.addEventListener('submit', handlePickupDropSubmit);
})();

async function handlePickupDropSubmit(e) {
  e.preventDefault();
  const job = document.getElementById('pdJob').value.trim();
  const type = document.querySelector('input[name="pdType"]:checked')?.value;
  const address = document.getElementById('pdAddress').value.trim();
  const sched = document.getElementById('pdSchedule').value;

  if (!job) return showAlert('pdAlert', 'Please enter your job number.');
  if (!address) return showAlert('pdAlert', 'Please enter your address.');

  const btn = e.submitter;
  btn.disabled = true; btn.textContent = '⏳ Submitting...';

  try {
    const res = await fetch('/api/pickup-drop/request', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ job_number: job, request_type: type, address, scheduled_at: sched || null })
    });
    const data = await res.json();
    if (!res.ok) { showAlert('pdAlert', data.detail || 'Failed. Check job number.'); return; }
    document.getElementById('pdForm').classList.add('hidden');
    document.getElementById('pdSuccess').classList.remove('hidden');
    document.getElementById('pdTypeDisplay').textContent = type;
    document.getElementById('pdAlert').innerHTML = '';
  } catch (err) { showAlert('pdAlert', 'Network error. Please try again.'); }
  finally { btn.disabled = false; btn.textContent = '🛵 Submit Request'; }
}

function showPdAlert(msg) { showAlert('pdAlert', msg, 'danger'); }

async function checkPdStatus() {
  const job = document.getElementById('statusJob').value.trim();
  if (!job) return;
  const box = document.getElementById('statusResult');
  const res = await fetch(`/api/pickup-drop/status/${encodeURIComponent(job)}`);
  const data = await res.json();

  if (!res.ok) {
    box.innerHTML = `<div class="alert alert-danger">❌ ${data.detail}</div>`;
  } else if (!data.length) {
    box.innerHTML = `<div class="alert alert-info">ℹ️ No pickup/drop requests found for this job number.</div>`;
  } else {
    box.innerHTML = data.map(r => `
      <div style="padding:12px;border:1px solid var(--border);border-radius:10px;margin-bottom:8px">
        <div style="display:flex;justify-content:space-between;align-items:center">
          <strong>${r.request_type === 'pickup' ? '🛵 Pickup' : '📦 Delivery'}</strong>
          <span class="badge badge-${r.status === 'Completed' ? 'done' : r.status === 'Assigned' ? 'repair' : 'pending'}">${r.status}</span>
        </div>
        <p style="font-size:.85rem;color:var(--text-lt);margin-top:6px">📍 ${r.address}</p>
        ${r.scheduled_at ? `<p style="font-size:.82rem;color:var(--text-lt)">🕐 ${new Date(r.scheduled_at).toLocaleString('en-IN')}</p>` : ''}
      </div>`).join('');
  }
  box.classList.remove('hidden');
}


/* ══════════════════════════════════════════════════════════════
   8. ADMIN PAGE
   All admin logic loaded here (no inline JS in admin.html)
══════════════════════════════════════════════════════════════ */
(function initAdminPage() {
  if (!document.getElementById('adminPass')) return;

  document.getElementById('adminPass').addEventListener('keydown', e => {
    if (e.key === 'Enter') adminLogin();
  });

  const modal = document.getElementById('bookingModal');
  if (modal) modal.addEventListener('click', e => { if (e.target === modal) closeModal(); });
})();

let ADMIN_SECRET = '';
let allAdminBookings = [];

const ADMIN_BADGE = {
  'Pending': 'badge-pending', 'Repairing': 'badge-repair', 'Testing': 'badge-testing',
  'Ready for Pickup': 'badge-ready', 'Completed': 'badge-done', 'Cancelled': 'badge-pending'
};

function showAdminAlert(id, msg, type) {
  const el = document.getElementById(id);
  if (!el) return;
  const icon = type === 'success' ? '✅' : type === 'info' ? 'ℹ️' : '❌';
  el.innerHTML = `<div class="alert alert-${type}" style="margin-top:10px">${icon} ${msg}</div>`;
  if (type === 'success') setTimeout(() => { if (el) el.innerHTML = ''; }, 4000);
}

async function adminLogin() {
  const pass = document.getElementById('adminPass').value.trim();
  if (!pass) return;
  const btn = document.querySelector('#loginCard button');
  btn.textContent = '⏳ Verifying...'; btn.disabled = true;
  try {
    const res = await fetch('/api/admin/dashboard', { headers: { 'x-admin-secret': pass } });
    if (res.status === 403) { showAdminAlert('loginAlert', 'Wrong password.', 'danger'); return; }
    ADMIN_SECRET = pass;
    const stats = await res.json();
    document.getElementById('loginCard').classList.add('hidden');
    document.getElementById('adminContent').classList.remove('hidden');
    document.getElementById('adminLogoutBtn').classList.remove('hidden');
    renderAdminStats(stats);
    loadAllBookings();
  } catch (e) { showAdminAlert('loginAlert', 'Network error.', 'danger'); }
  finally { btn.textContent = 'Login →'; btn.disabled = false; }
}

function adminLogout() {
  ADMIN_SECRET = '';
  document.getElementById('loginCard').classList.remove('hidden');
  document.getElementById('adminContent').classList.add('hidden');
  document.getElementById('adminLogoutBtn').classList.add('hidden');
  document.getElementById('adminPass').value = '';
}

function switchTab(btn) {
  document.querySelectorAll('.admin-tab').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.admin-tab-content').forEach(c => c.classList.add('hidden'));
  btn.classList.add('active');
  document.getElementById(btn.dataset.tab).classList.remove('hidden');
  if (btn.dataset.tab === 'tabPickups') loadPickups();
}

function renderAdminStats(s) {
  const rev = document.getElementById('revenueDisplay');
  if (rev) rev.textContent = `₹${Number(s.total_revenue).toLocaleString('en-IN')}`;
  const grid = document.getElementById('statsGrid');
  if (!grid) return;
  grid.innerHTML = `
    <div class="stat-card"><div class="num">${s.total_bookings}</div><div class="lbl">Total Bookings</div></div>
    <div class="stat-card"><div class="num" style="color:#f9a825">${s.pending}</div><div class="lbl">Pending</div></div>
    <div class="stat-card"><div class="num" style="color:var(--primary)">${s.repairing}</div><div class="lbl">Repairing</div></div>
    <div class="stat-card"><div class="num" style="color:#7b1fa2">${s.testing}</div><div class="lbl">Testing</div></div>
    <div class="stat-card"><div class="num" style="color:var(--success)">${s.ready_for_pickup}</div><div class="lbl">Ready</div></div>
    <div class="stat-card"><div class="num" style="color:#558b2f">${s.completed}</div><div class="lbl">Completed</div></div>
    <div class="stat-card"><div class="num" style="color:var(--danger)">${s.cancelled || 0}</div><div class="lbl">Cancelled</div></div>
    <div class="stat-card"><div class="num" style="color:var(--accent)">${s.pending_pickups || 0}</div><div class="lbl">Pending Pickups</div></div>`;
}

async function refreshDashboard() {
  const res = await fetch('/api/admin/dashboard', { headers: { 'x-admin-secret': ADMIN_SECRET } });
  renderAdminStats(await res.json());
}

async function loadAllBookings() {
  const res = await fetch('/api/admin/bookings', { headers: { 'x-admin-secret': ADMIN_SECRET } });
  const raw = await res.json();
  // Sort bookings by created_at descending using Quick Sort
  allAdminBookings = quickSort(raw, (a, b) => new Date(b.created_at) - new Date(a.created_at));
  renderBookings(allAdminBookings);
  renderRecent(allAdminBookings.slice(0, 5));
}

function renderBookings(data) {
  const body = document.getElementById('bookingsBody');
  const cnt = document.getElementById('bookingsCount');
  if (cnt) cnt.textContent = `Showing ${data.length} booking(s)`;
  if (!body) return;
  body.innerHTML = data.length
    ? data.map(b => `<tr>
        <td><strong style="color:var(--primary);cursor:pointer" onclick="viewDetail('${b.job_number}')">${b.job_number}</strong></td>
        <td>${b.name}</td><td>${b.phone}</td>
        <td>${b.phone_brand} ${b.phone_model}</td>
        <td>${b.service}</td>
        <td><span style="font-size:.8rem;padding:3px 10px;border-radius:50px;background:var(--bg)">${b.booking_type}</span></td>
        <td><span class="badge ${ADMIN_BADGE[b.status] || 'badge-pending'}">${b.status}</span></td>
        <td>₹${b.advance_paid || 0}</td>
        <td>${b.total_amount > 0 ? '₹' + b.total_amount : '—'}</td>
        <td style="font-size:.82rem;white-space:nowrap">${new Date(b.created_at).toLocaleDateString('en-IN')}</td>
        <td><button onclick="prefillStatus('${b.job_number}')" class="btn btn-sm btn-primary" style="padding:5px 10px;font-size:.78rem">✏️ Edit</button></td>
      </tr>`).join('')
    : '<tr><td colspan="11" style="text-align:center;padding:32px;color:var(--text-lt)">No bookings found</td></tr>';
}

function renderRecent(data) {
  const el = document.getElementById('recentBody');
  if (!el) return;
  el.innerHTML = data.map(b => `<tr>
    <td><strong style="color:var(--primary);cursor:pointer" onclick="viewDetail('${b.job_number}')">${b.job_number}</strong></td>
    <td>${b.name}</td><td>${b.phone_brand} ${b.phone_model}</td><td>${b.service}</td>
    <td><span class="badge ${ADMIN_BADGE[b.status] || 'badge-pending'}">${b.status}</span></td>
    <td style="font-size:.82rem">${new Date(b.created_at).toLocaleDateString('en-IN')}</td>
  </tr>`).join('');
}

function filterBookings() {
  const q = document.getElementById('tableSearch').value.toLowerCase();
  const st = document.getElementById('filterStatus').value;

  let filtered = allAdminBookings.filter(b =>
    (!st || b.status === st) &&
    (!q || b.job_number.toLowerCase().includes(q) ||
      b.name.toLowerCase().includes(q) ||
      b.phone.includes(q) ||
      (b.phone_brand + ' ' + b.phone_model).toLowerCase().includes(q))
  );

  // If query looks like a job number prefix, use Binary Search
  if (q.startsWith('skr')) {
    // Sort by job_number for binary search
    const sortedByJob = quickSort([...allAdminBookings], (a, b) => a.job_number.localeCompare(b.job_number));
    const bsResults = binarySearchPrefix(sortedByJob, q.toUpperCase(), b => b.job_number);
    if (bsResults.length) filtered = bsResults;
  }

  renderBookings(filtered);
}

function prefillStatus(jobNum) {
  const tab = document.querySelector('[data-tab="tabStatus"]');
  if (tab) tab.click();
  document.getElementById('updateJob').value = jobNum;
  document.getElementById('amtJob').value = jobNum;
  document.getElementById('updateJob').scrollIntoView({ behavior: 'smooth', block: 'center' });
  document.getElementById('updateJob').focus();
}

async function doUpdateStatus() {
  const job = document.getElementById('updateJob').value.trim();
  const status = document.getElementById('updateStatus').value;
  const notes = document.getElementById('updateNotes').value.trim();
  if (!job) { showAdminAlert('updateAlert', 'Please enter a Job Number first.', 'danger'); document.getElementById('updateJob').focus(); return; }
  const btn = document.getElementById('updateBtn');
  if (btn) { btn.textContent = '⏳ Updating...'; btn.disabled = true; }
  try {
    const res = await fetch(`/api/admin/update-status?job_number=${encodeURIComponent(job)}&status=${encodeURIComponent(status)}&notes=${encodeURIComponent(notes)}`,
      { method: 'POST', headers: { 'x-admin-secret': ADMIN_SECRET } });
    const data = await res.json();
    if (res.ok) {
      showAdminAlert('updateAlert', `<strong>${job}</strong> → <strong>${status}</strong>`, 'success');
      document.getElementById('updateNotes').value = '';
      loadAllBookings(); refreshDashboard();
    } else { showAdminAlert('updateAlert', data.detail || 'Update failed.', 'danger'); }
  } catch (e) { showAdminAlert('updateAlert', 'Network error.', 'danger'); }
  finally { if (btn) { btn.textContent = '✅ Update Status'; btn.disabled = false; } }
}

function quickStatus(status) {
  const job = document.getElementById('updateJob').value.trim();
  if (!job) { showAdminAlert('updateAlert', 'Please enter Job Number first.', 'danger'); document.getElementById('updateJob').focus(); return; }
  document.getElementById('updateStatus').value = status;
  doUpdateStatus();
}

async function doSetAmount() {
  const job = document.getElementById('amtJob').value.trim();
  const amt = document.getElementById('amtValue').value;
  if (!job || !amt) { showAdminAlert('amtAlert', 'Job number and amount required.', 'danger'); return; }
  const btn = document.getElementById('amtBtn');
  if (btn) { btn.textContent = '⏳ Saving...'; btn.disabled = true; }
  try {
    const res = await fetch(`/api/admin/set-amount/${encodeURIComponent(job)}?amount=${amt}`,
      { method: 'POST', headers: { 'x-admin-secret': ADMIN_SECRET } });
    const data = await res.json();
    if (res.ok) { showAdminAlert('amtAlert', `₹${Number(amt).toLocaleString('en-IN')} saved for <strong>${job}</strong>`, 'success'); loadAllBookings(); }
    else { showAdminAlert('amtAlert', data.detail || 'Failed.', 'danger'); }
  } catch (e) { showAdminAlert('amtAlert', 'Network error.', 'danger'); }
  finally { if (btn) { btn.textContent = '💾 Save Amount'; btn.disabled = false; } }
}

async function viewDetail(jn) {
  document.getElementById('modalTitle').textContent = `📋 ${jn}`;
  document.getElementById('modalBody').innerHTML = '<p style="text-align:center;padding:24px;color:var(--text-lt)">⏳ Loading...</p>';
  document.getElementById('bookingModal').classList.remove('hidden');
  const res = await fetch(`/api/admin/booking/${jn}`, { headers: { 'x-admin-secret': ADMIN_SECRET } });
  const d = await res.json();
  if (!res.ok) { document.getElementById('modalBody').innerHTML = `<p style="color:red">${d.detail}</p>`; return; }
  const row = (k, v) => `<div class="detail-row"><span class="key">${k}</span><span class="value">${v}</span></div>`;
  document.getElementById('modalBody').innerHTML = `
    <div class="booking-detail-card" style="margin-bottom:16px">
      ${row('Customer', `${d.name} · ${d.phone}`)} ${row('Email', d.email || '—')}
      ${row('Device', `${d.phone_brand} ${d.phone_model}`)} ${row('Service', d.service)}
      ${row('Issue', d.issue_detail || '—')} ${row('Type', d.booking_type)}
      ${row('Date/Time', `${d.preferred_date || '—'} ${d.preferred_time || ''}`)}
      ${row('Status', `<span class="badge ${ADMIN_BADGE[d.status] || 'badge-pending'}">${d.status}</span>`)}
      ${row('Advance', `<span style="color:var(--success);font-weight:700">₹${d.advance_paid}</span>`)}
      ${row('Total', d.total_amount > 0 ? `<span style="color:var(--primary);font-weight:700">₹${d.total_amount}</span>` : '—')}
    </div>
    ${d.logs && d.logs.length ? `<h4 style="margin-bottom:10px;font-size:.9rem;color:var(--dark)">🕐 Repair Timeline</h4>
    <div class="timeline" style="margin-bottom:20px">
      ${[...d.logs].reverse().map(l => `<div class="timeline-item"><div class="timeline-dot"></div>
        <div class="timeline-content"><h4>${l.stage} <small style="font-weight:400;color:var(--text-lt)">by ${l.updated_by || 'Admin'}</small></h4>
        <p>${l.notes || ''} · ${new Date(l.logged_at).toLocaleString('en-IN')}</p></div></div>`).join('')}
    </div>` : ''}
    ${d.payments && d.payments.length ? `<h4 style="margin-bottom:10px;font-size:.9rem;color:var(--dark)">💳 Payments</h4>
    <div style="margin-bottom:20px">
      ${d.payments.map(p => `<div style="display:flex;justify-content:space-between;padding:8px 12px;background:var(--bg);border-radius:8px;margin-bottom:6px;font-size:.88rem">
        <span>₹${p.amount} · ${p.type} · ${p.method}</span>
        <span class="badge ${p.status === 'success' ? 'badge-done' : 'badge-pending'}">${p.status}</span></div>`).join('')}
    </div>` : ''}
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:8px">
      <button onclick="prefillStatus('${d.job_number}');closeModal()" class="btn btn-primary btn-sm">✏️ Update Status</button>
      <a href="/tracking?job=${d.job_number}" target="_blank" class="btn btn-outline btn-sm">🔍 Track</a>
      <a href="https://wa.me/${d.phone.replace(/\D/g, '')}?text=Hi+${encodeURIComponent(d.name)}%2C+your+repair+${d.job_number}+is+${encodeURIComponent(d.status)}."
        target="_blank" class="btn btn-whatsapp btn-sm">💬 WhatsApp</a>
    </div>`;
}

function closeModal() { document.getElementById('bookingModal').classList.add('hidden'); }

async function loadPickups() {
  if (!ADMIN_SECRET) return;
  const res = await fetch('/api/admin/pickups', { headers: { 'x-admin-secret': ADMIN_SECRET } });
  const data = await res.json();
  const box = document.getElementById('pickupsList');
  if (!box) return;
  if (!data.length) { box.innerHTML = '<div class="alert alert-info">ℹ️ No pickup/drop requests yet.</div>'; return; }
  box.innerHTML = data.map(pd => `
    <div style="border:1px solid var(--border);border-radius:12px;padding:18px;margin-bottom:12px;display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:12px">
      <div>
        <div style="font-weight:700;margin-bottom:4px">${pd.request_type === 'pickup' ? '🛵 Pickup' : '📦 Delivery'}
          <strong style="color:var(--primary);margin-left:8px">${pd.job_number}</strong></div>
        <p style="font-size:.9rem;margin-bottom:2px">👤 ${pd.customer} · 📞 <a href="tel:${pd.phone}">${pd.phone}</a></p>
        <p style="font-size:.88rem;color:var(--text-lt)">📍 ${pd.address}</p>
        ${pd.scheduled_at ? `<p style="font-size:.82rem;color:var(--text-lt)">🕐 ${new Date(pd.scheduled_at).toLocaleString('en-IN')}</p>` : ''}
        <p style="font-size:.8rem;color:var(--text-lt)">Requested: ${new Date(pd.created_at).toLocaleDateString('en-IN')}</p>
      </div>
      <div style="display:flex;flex-direction:column;align-items:flex-end;gap:8px">
        <span class="badge ${pd.status === 'Completed' ? 'badge-done' : pd.status === 'Assigned' ? 'badge-repair' : 'badge-pending'}">${pd.status}</span>
        <div style="display:flex;gap:6px;flex-wrap:wrap">
          <button onclick="updatePickup(${pd.id},'Assigned')"  class="btn btn-sm" style="background:#e3f2fd;color:var(--primary);padding:5px 10px;font-size:.78rem">✅ Assign</button>
          <button onclick="updatePickup(${pd.id},'Completed')" class="btn btn-sm" style="background:#e8f5e9;color:var(--success);padding:5px 10px;font-size:.78rem">🎉 Done</button>
          <a href="https://wa.me/${pd.phone.replace(/\D/g, '')}?text=Hi+${encodeURIComponent(pd.customer)}%2C+your+${pd.request_type}+for+${pd.job_number}+is+${encodeURIComponent(pd.status)}."
            target="_blank" class="btn btn-sm btn-whatsapp" style="padding:5px 10px;font-size:.78rem">💬</a>
        </div>
      </div>
    </div>`).join('');
}

async function updatePickup(id, status) {
  await fetch(`/api/admin/pickup-status?pickup_id=${id}&status=${status}`, { method: 'POST', headers: { 'x-admin-secret': ADMIN_SECRET } });
  loadPickups();
}
