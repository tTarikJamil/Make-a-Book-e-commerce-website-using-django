const MenuOpenButton = document.querySelector("#menu-open-btn");
MenuOpenButton.addEventListener("click", () => {
  document.body.classList.toggle("show-menu");
});

const MenuCloseButton = document.querySelector("#menu-close-btn");
MenuCloseButton.addEventListener("click", () => {
  document.body.classList.remove("show-menu");
});

const btn = document.getElementById("bookOptionBtn");
const options = document.getElementById("bookOptions");

btn.addEventListener("click", (e) => {
  e.preventDefault();
  options.style.display = options.style.display === "block" ? "none" : "block";
});

window.addEventListener("click", (e) => {
  if (!btn.contains(e.target) && !options.contains(e.target)) {
    options.style.display = "none";
  }
});

const nextBtn = document.querySelector(".next-btn");
const prevBtn = document.querySelector(".prev-btn");
const slides = document.querySelectorAll(".hero-section .slide");

if (nextBtn && prevBtn && slides.length > 0) {
  let index = 0;

  function showSlide(i) {
    slides.forEach((slide) => slide.classList.remove("active"));
    slides[i].classList.add("active");
  }

  nextBtn.addEventListener("click", () => {
    index = (index + 1) % slides.length;
    showSlide(index);
  });

  prevBtn.addEventListener("click", () => {
    index = (index - 1 + slides.length) % slides.length;
    showSlide(index);
  });

  setInterval(() => {
    index = (index + 1) % slides.length;
    showSlide(index);
  }, 4000);
}

document.addEventListener("DOMContentLoaded", () => {
  const sections = document.querySelectorAll(".section-content");

  sections.forEach((section) => {
    const list = section.querySelector(".list-of-books");
    const nextBtn = section.querySelector(".next");
    const prevBtn = section.querySelector(".prev");
    if (list && nextBtn && prevBtn) {
      nextBtn.addEventListener("click", () => {
        list.scrollLeft += 250;
      });

      prevBtn.addEventListener("click", () => {
        list.scrollLeft -= 250;
      });
    }
  });
});

const swiper = new Swiper(".slider-wrapper", {
  loop: true,
  grabCursor: true,
  spaceBetween: 25,

  // If we need pagination
  pagination: {
    el: ".swiper-pagination",
    clickable: true,
    dynamicBullets: true,
  },

  // Navigation arrows
  navigation: {
    nextEl: ".swiper-button-next",
    prevEl: ".swiper-button-prev",
  },

  breakpoints: {
    0: {
      slidesPerView: 1,
    },
    768: {
      slidesPerView: 2,
    },
    1024: {
      slidesPerView: 3,
    },
  },
});
