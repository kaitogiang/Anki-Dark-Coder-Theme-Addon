// Dark Coder Theme for Anki - JavaScript Enhancements

(function () {
    'use strict';

    // Wait for DOM to be ready
    function initTheme() {
        // Apply theme to dynamically loaded content
        applyThemeToDynamicContent();

        // Enhance code blocks with syntax highlighting colors
        enhanceCodeBlocks();

        // Add smooth transitions
        addSmoothTransitions();

        // Fix button hover styles
        fixButtonHoverStyles();

        // Customize scrollbar appearance
        customizeScrollbars();
    }

    function applyThemeToDynamicContent() {
        // Use MutationObserver to watch for new content
        const observer = new MutationObserver(function (mutations) {
            mutations.forEach(function (mutation) {
                if (mutation.addedNodes.length) {
                    enhanceCodeBlocks();
                    addSmoothTransitions();
                }
            });
        });

        // Observe changes to the document body
        observer.observe(document.body, {
            childList: true,
            subtree: true
        });

        // Also fix buttons when new content is added
        const buttonObserver = new MutationObserver(function (mutations) {
            mutations.forEach(function (mutation) {
                if (mutation.addedNodes.length) {
                    fixButtonHoverStyles();
                }
            });
        });

        buttonObserver.observe(document.body, {
            childList: true,
            subtree: true
        });
    }

    function enhanceCodeBlocks() {
        // Find all code blocks and apply syntax highlighting colors
        const codeBlocks = document.querySelectorAll('pre code, code');

        codeBlocks.forEach(function (code) {
            // Add class for styling if not already present
            if (!code.classList.contains('coder-theme-enhanced')) {
                code.classList.add('coder-theme-enhanced');

                // Apply inline styles for better compatibility
                if (code.parentElement.tagName === 'PRE') {
                    code.parentElement.style.backgroundColor = '#1e1e1e';
                    code.parentElement.style.border = '1px solid #3e3e42';
                    code.parentElement.style.borderRadius = '4px';
                    code.parentElement.style.padding = '12px';
                }
            }
        });
    }

    function addSmoothTransitions() {
        // Add smooth transitions to interactive elements
        const interactiveElements = document.querySelectorAll('button, a, .button, input, textarea, select');

        interactiveElements.forEach(function (el) {
            if (!el.style.transition) {
                el.style.transition = 'all 0.2s ease';
            }
        });
    }

    function fixButtonHoverStyles() {
        // Fix button hover styles to prevent white background
        const buttons = document.querySelectorAll('button, .button');

        buttons.forEach(function (button) {
            // Remove any white background styles
            if (button.style.backgroundColor === 'white' ||
                button.style.backgroundColor === '#fff' ||
                button.style.backgroundColor === '#ffffff') {
                button.style.backgroundColor = '#0e639c';
            }

            // Add hover event listener to prevent white background
            button.addEventListener('mouseenter', function (e) {
                if (this.style.backgroundColor === 'white' ||
                    this.style.backgroundColor === '#fff' ||
                    this.style.backgroundColor === '#ffffff') {
                    this.style.backgroundColor = '#0e639c';
                    this.style.background = '#0e639c';
                    this.style.opacity = '0.85';
                }
            });

            // Ensure background stays correct on hover
            const originalHover = button.onmouseenter;
            button.onmouseenter = function (e) {
                this.style.backgroundColor = '#0e639c';
                this.style.background = '#0e639c';
                this.style.opacity = '0.85';
                if (originalHover) originalHover.call(this, e);
            };
        });
    }

    function customizeScrollbars() {
        // Additional scrollbar customization for better appearance
        const style = document.createElement('style');
        style.textContent = `
            /* Additional scrollbar styles */
            * {
                scrollbar-width: thin;
                scrollbar-color: #424242 #1e1e1e;
            }
        `;
        document.head.appendChild(style);
    }

    // Initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initTheme);
    } else {
        initTheme();
    }

    // Also initialize on Anki's update hooks
    if (typeof onUpdateHook !== 'undefined') {
        onUpdateHook.push(function () {
            initTheme();
        });
    }

    if (typeof onShownHook !== 'undefined') {
        onShownHook.push(function () {
            initTheme();
        });
    }

    // Re-initialize after a short delay to catch any late-loading content
    setTimeout(initTheme, 100);
    setTimeout(initTheme, 500);
    setTimeout(initTheme, 1000);
})();

