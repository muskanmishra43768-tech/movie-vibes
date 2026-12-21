/* =========================================
   MOVIE VIBES - MAIN JAVASCRIPT
========================================= */

document.addEventListener("DOMContentLoaded", function () {

    // 1. Flash Message Auto Hide
    const flashMessages = document.querySelectorAll(".flash-message");

    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.transition = "opacity 0.5s ease";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);

    });


    // 2. Password Confirmation Validation
    const registerForm = document.querySelector(
        'form[action*="register"]'
    );

    if (registerForm) {

        registerForm.addEventListener("submit", function (event) {

            const password = document.getElementById("password");
            const confirmPassword = document.getElementById("confirm_password");

            if (password && confirmPassword) {

                if (password.value !== confirmPassword.value) {

                    event.preventDefault();

                    alert("Passwords do not match!");

                    confirmPassword.focus();

                }

            }

        });

    }


    // 3. Movie Search Input Validation
    const movieSearchForm = document.querySelector(
        ".movie-search-form"
    );

    if (movieSearchForm) {

        movieSearchForm.addEventListener("submit", function (event) {

            const searchInput = movieSearchForm.querySelector(
                'input[name="search"]'
            );

            if (!searchInput.value.trim()) {

                event.preventDefault();

                alert("Please enter a movie name!");

                searchInput.focus();

            }

        });

    }


    // 4. Similar Movie Search Validation
    const similarSearchForm = document.querySelector(
        ".similar-search-form"
    );

    if (similarSearchForm) {

        similarSearchForm.addEventListener("submit", function (event) {

            const movieInput = similarSearchForm.querySelector(
                'input[name="movie"]'
            );

            if (!movieInput.value.trim()) {

                event.preventDefault();

                alert("Please enter a movie title!");

                movieInput.focus();

            }

        });

    }


    // 5. Smooth Scroll
    document.querySelectorAll('a[href^="#"]').forEach(function (link) {

        link.addEventListener("click", function (event) {

            const target = document.querySelector(
                link.getAttribute("href")
            );

            if (target) {

                event.preventDefault();

                target.scrollIntoView({
                    behavior: "smooth"
                });

            }

        });

    });


    // 6. Movie Card Animation
    const movieCards = document.querySelectorAll(
        ".movie-card, .dashboard-card, .feature-card"
    );

    const observer = new IntersectionObserver(function (entries) {

        entries.forEach(function (entry) {

            if (entry.isIntersecting) {

                entry.target.style.opacity = "1";
                entry.target.style.transform = "translateY(0)";

                observer.unobserve(entry.target);

            }

        });

    }, {
        threshold: 0.1
    });


    movieCards.forEach(function (card) {

        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";
        card.style.transition = "opacity 0.6s ease, transform 0.6s ease";

        observer.observe(card);

    });


    // 7. Current Year in Console
    console.log("🎬 Welcome to Movie Vibes!");
    console.log("Discover. Explore. Enjoy.");

});