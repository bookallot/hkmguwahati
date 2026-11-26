/**
 * Hare Krishna Mandir Guwahati - Main Interactive JavaScript
 * Powers navigation, live darshan calculations, modal interactions, and smooth scrolling.
 */
document.addEventListener('DOMContentLoaded', function () {
  // 1. Live Temple Darshan Status Checker
  function updateDarshanStatus() {
    const statusElem = document.getElementById('live-darshan-status');
    if (!statusElem) return;

    const now = new Date();
    const hours = now.getHours();
    const minutes = now.getMinutes();
    const currentMins = hours * 60 + minutes;

    // Morning: 4:15 AM (255) to 1:00 PM (780)
    // Evening: 4:00 PM (960) to 8:00 PM (1200)
    const isMorningOpen = currentMins >= 255 && currentMins <= 780;
    const isEveningOpen = currentMins >= 960 && currentMins <= 1200;

    if (isMorningOpen || isEveningOpen) {
      statusElem.innerHTML = '<span class="pulse-indicator"></span> <strong>Temple Darshan: OPEN NOW</strong> (Hari Bol!)';
      statusElem.style.color = '#27ae60';
    } else {
      let nextOpen = currentMins < 255 ? '4:15 AM' : (currentMins < 960 ? '4:00 PM' : 'Tomorrow 4:15 AM');
      statusElem.innerHTML = '<span style="display:inline-block;width:10px;height:10px;background:#e74c3c;border-radius:50%;margin-right:6px;"></span> <strong>Temple Closed for Bhoga/Alankara</strong> (Opens at ' + nextOpen + ')';
      statusElem.style.color = '#c0392b';
    }
  }
  updateDarshanStatus();
  setInterval(updateDarshanStatus, 60000);

  // 2. Donation Modal Populator
  const liveDonationModal = document.getElementById('liveDonationModal');
  if (liveDonationModal) {
    liveDonationModal.addEventListener('show.bs.modal', function (event) {
      const button = event.relatedTarget;
      if (button) {
        const seva = button.getAttribute('data-seva') || 'Annadanam Seva';
        const amt = button.getAttribute('data-amt') || '2500';
        const titleInput = document.getElementById('modal-seva-title');
        const amtInput = document.getElementById('modal-seva-amt');
        if (titleInput) titleInput.value = seva;
        if (amtInput) amtInput.value = amt;
      }
    });
  }

  // 3. Scroll to Top Button
  const scrollUpBtn = document.getElementById('scrollUpBtn');
  if (scrollUpBtn) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 300) {
        scrollUpBtn.style.display = 'flex';
      } else {
        scrollUpBtn.style.display = 'none';
      }
    });
    scrollUpBtn.addEventListener('click', function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // 4. Highlight Active Page in Navbar
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.navbar-nav .nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href === currentPage || (currentPage === '' && href === 'index.html')) {
      link.parentElement.classList.add('active');
    }
  });
});
