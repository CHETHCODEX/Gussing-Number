// Get the elements
const menuButton = document.getElementById('menu-btn');
const mobileMenu = document.getElementById('menu');

// Add an event listener to the menu button
menuButton.addEventListener('click', () => {
  // Toggle the 'hidden' class on the mobile menu
  mobileMenu.classList.toggle('hidden');
});