document.addEventListener("DOMContentLoaded", function () {
  /* ===== SIDEBAR ===== */
  const sidebar = document.getElementById("sidebar");
  const toggleBtn = document.getElementById("sidebarToggle");
  const overlay = document.getElementById("sidebarOverlay");

  if (toggleBtn) {
    toggleBtn.addEventListener("click", function () {
      if (window.innerWidth <= 768) {
        sidebar.classList.toggle("mobile-open");
        overlay.classList.toggle("open");
      } else {
        sidebar.classList.toggle("collapsed");
      }
    });
  }

  if (overlay) {
    overlay.addEventListener("click", function () {
      sidebar.classList.remove("mobile-open");
      overlay.classList.remove("open");
    });
  }

  /* ===== AUTO-DISMISS ALERTS ===== */
  document.querySelectorAll(".alert").forEach(function (alert) {
    setTimeout(function () {
      if (alert.parentElement) alert.remove();
    }, 5000);
  });

  /* ===== PASSWORD TOGGLE ===== */
  window.togglePassword = function (inputId, btn) {
    const input = document.getElementById(inputId);
    if (!input) return;
    const type = input.getAttribute("type") === "password" ? "text" : "password";
    input.setAttribute("type", type);
    btn.textContent = type === "password" ? "👁️" : "🙈";
  };

  /* ===== PASSWORD STRENGTH ===== */
  const pwInput = document.getElementById("regPassword");
  const strengthBars = document.querySelectorAll("#passwordStrength .bar");
  if (pwInput && strengthBars.length) {
    pwInput.addEventListener("input", function () {
      const val = pwInput.value;
      let score = 0;
      if (val.length >= 6) score++;
      if (val.length >= 10) score++;
      if (/[A-Z]/.test(val) && /[a-z]/.test(val)) score++;
      if (/\d/.test(val) && /[^a-zA-Z0-9]/.test(val)) score++;

      const levels = ["", "weak", "medium", "strong", "strong"];
      strengthBars.forEach(function (bar, idx) {
        bar.className = "bar" + (idx < score ? " active " + levels[score] : "");
      });
    });
  }

  /* ===== NOTIFICATIONS ===== */
  const notifBtn = document.getElementById("notifBtn");
  const notifDropdown = document.getElementById("notifDropdown");
  const notifList = document.getElementById("notifList");
  const notifBadge = document.getElementById("notifBadge");

  function loadNotifications() {
    fetch("/notifications/unread")
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (notifBadge) notifBadge.textContent = data.count;
        if (notifList) {
          if (data.notifications.length === 0) {
            notifList.innerHTML = '<div class="notif-empty">No notifications</div>';
          } else {
            notifList.innerHTML = data.notifications.map(function (n) {
              var icon = n.type === "warning" ? "⚠️" : n.type === "success" ? "✅" : "ℹ️";
              var iconClass = n.type === "warning" ? "warning" : n.type === "success" ? "success" : "info";
              var time = n.created_at ? new Date(n.created_at).toLocaleString() : "";
              return '<div class="notif-item" data-id="' + n.id + '">' +
                '<div class="notif-icon ' + iconClass + '">' + icon + '</div>' +
                '<div class="notif-content">' +
                '<div class="notif-title">' + n.title + '</div>' +
                '<div class="notif-message">' + n.message + '</div>' +
                '<div class="notif-time">' + time + '</div>' +
                '</div></div>';
            }).join("");
            notifList.querySelectorAll(".notif-item").forEach(function (el) {
              el.addEventListener("click", function () {
                var id = this.getAttribute("data-id");
                fetch("/notifications/mark-read/" + id, { method: "POST" })
                  .then(function () { loadNotifications(); });
              });
            });
          }
        }
      });
  }

  if (notifBtn && notifDropdown) {
    notifBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      notifDropdown.classList.toggle("open");
      if (notifDropdown.classList.contains("open")) loadNotifications();
    });
    document.addEventListener("click", function () {
      notifDropdown.classList.remove("open");
    });
    notifDropdown.addEventListener("click", function (e) {
      e.stopPropagation();
    });
  }

  var markAllBtn = document.getElementById("markAllRead");
  if (markAllBtn) {
    markAllBtn.addEventListener("click", function () {
      fetch("/notifications/mark-all-read", { method: "POST" })
        .then(function () { loadNotifications(); });
    });
  }

  if (notifBadge) loadNotifications();

  /* ===== LIVE INVENTORY SEARCH ===== */
  const invSearch = document.getElementById("inventorySearch");
  if (invSearch) {
    let debounceTimer;
    invSearch.addEventListener("input", function () {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(function () {
        if (typeof updateInventory === "function") {
          updateInventory(1);
        }
      }, 300);
    });
  }

  /* ===== PROFILE MODAL ===== */
  const profileModalOverlay = document.getElementById("profileModalOverlay");
  const profileImgInput = document.getElementById("profileImgInput");
  const profileAvatarPreview = document.getElementById("profileAvatarPreview");

  window.openProfileModal = function () {
    if (profileModalOverlay) profileModalOverlay.classList.add("open");
  };

  window.closeProfileModal = function () {
    if (profileModalOverlay) profileModalOverlay.classList.remove("open");
  };

  if (profileModalOverlay) {
    profileModalOverlay.addEventListener("click", function (e) {
      if (e.target === profileModalOverlay) closeProfileModal();
    });
  }

  if (profileImgInput) {
    profileImgInput.addEventListener("change", function (e) {
      var file = e.target.files[0];
      if (file) {
        var reader = new FileReader();
        reader.onload = function (ev) {
          if (profileAvatarPreview) {
            profileAvatarPreview.innerHTML = '<img src="' + ev.target.result + '" alt="Avatar">';
          }
        };
        reader.readAsDataURL(file);
      }
    });
  }
});