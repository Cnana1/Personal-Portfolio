// -----------------------------
// General Tab Functionality (Main Tabs like Home, Startup, Projects)
// -----------------------------
function openTab(evt, tabName) {
  const tabcontent = document.getElementsByClassName("tab-content");
  const tablinks = document.getElementsByClassName("tab-link");

  // Hide all main tab content
  for (let i = 0; i < tabcontent.length; i++) {
    tabcontent[i].style.display = "none";
  }

  // Remove active state from main tab buttons
  for (let i = 0; i < tablinks.length; i++) {
    tablinks[i].classList.remove("active");
  }

  // Show selected main tab and activate button
  document.getElementById(tabName).style.display = "block";
  if (evt && evt.currentTarget) evt.currentTarget.classList.add("active");

  // --- Handle Snapshots of Life visibility ---
  const snapshotsSection = document.querySelector('.snapshots-section');
  if (snapshotsSection) {
    if (tabName === "Home") {
      snapshotsSection.style.display = "block";
    } else {
      snapshotsSection.style.display = "none";
      hideAllSnapshotTabs(); // Hide snapshot sub-tabs when leaving Home
    }
  }
}

// -----------------------------
// Helper Function: Hide all Snapshot of Life tabs
// -----------------------------
function hideAllSnapshotTabs() {
  document.querySelectorAll('.snapshots-section .tab-content').forEach(content => {
    content.style.display = "none";
    content.classList.remove('active');
  });

  document.querySelectorAll('.snapshots-section .tab').forEach(tab => {
    tab.classList.remove('active');
  });
}

// -----------------------------
// Snapshots of Life Tabs (Inside Home Tab)
// -----------------------------
document.querySelectorAll('.snapshots-section .tab').forEach(tab => {
  tab.addEventListener('click', () => {
    const tabName = tab.dataset.tab;

    // Hide all other snapshot tabs
    document.querySelectorAll('.snapshots-section .tab-content').forEach(content => {
      content.style.display = "none";
      content.classList.remove('active');
    });

    document.querySelectorAll('.snapshots-section .tab').forEach(t => t.classList.remove('active'));

    // Show clicked snapshot tab
    tab.classList.add('active');
    const activeContent = document.getElementById(tabName);
    if (activeContent) {
      activeContent.style.display = "block";
      activeContent.classList.add('active');

      // Smooth fade-in animation
      activeContent.style.opacity = 0;
      setTimeout(() => {
        activeContent.style.transition = 'opacity 0.4s ease';
        activeContent.style.opacity = 1;
      }, 50);
    }
  });
});

// -----------------------------
// Initialize Default Tabs
// -----------------------------
window.addEventListener('DOMContentLoaded', () => {
  // Default main tab (Home)
  openTab(null, 'Home');

  // Default snapshot tab — "Successes"
  const defaultSnapshotTab = document.querySelector('.snapshots-section .tab[data-tab="successes"]');
  const defaultSnapshotContent = document.getElementById('successes');

  if (defaultSnapshotTab && defaultSnapshotContent) {
    defaultSnapshotTab.classList.add('active');
    defaultSnapshotContent.style.display = "block";
    defaultSnapshotContent.classList.add('active');
  }
});

