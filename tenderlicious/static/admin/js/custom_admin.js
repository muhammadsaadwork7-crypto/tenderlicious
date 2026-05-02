/* ==================== TENDERLICIOUS ADMIN CUSTOM JAVASCRIPT ==================== */

(function() {
    'use strict';

    // Wait for DOM to be fully loaded
    document.addEventListener('DOMContentLoaded', function() {
        
        // ==================== ENHANCED ANIMATIONS ====================
        
        // Smooth scroll to top
        const scrollToTopBtn = document.createElement('button');
        scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
        scrollToTopBtn.className = 'scroll-to-top-btn';
        scrollToTopBtn.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            color: white;
            font-size: 20px;
            cursor: pointer;
            opacity: 0;
            transition: all 0.3s ease;
            z-index: 1000;
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
        `;
        
        document.body.appendChild(scrollToTopBtn);
        
        // Show/hide scroll to top button
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                scrollToTopBtn.style.opacity = '1';
            } else {
                scrollToTopBtn.style.opacity = '0';
            }
        });
        
        // Scroll to top on click
        scrollToTopBtn.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
        
        // Hover effect for scroll button
        scrollToTopBtn.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.boxShadow = '0 8px 20px rgba(102, 126, 234, 0.4)';
        });
        
        scrollToTopBtn.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '0 5px 15px rgba(102, 126, 234, 0.3)';
        });
        
        // ==================== FORM ENHANCEMENTS ====================
        
        // Auto-resize textareas
        const textareas = document.querySelectorAll('textarea');
        textareas.forEach(function(textarea) {
            textarea.style.minHeight = '100px';
            textarea.addEventListener('input', function() {
                this.style.height = 'auto';
                this.style.height = (this.scrollHeight) + 'px';
            });
        });
        
        // Add floating labels effect to inputs
        const inputs = document.querySelectorAll('.form-control');
        inputs.forEach(function(input) {
            if (input.value) {
                input.parentElement.classList.add('focused');
            }
            
            input.addEventListener('focus', function() {
                this.parentElement.classList.add('focused');
            });
            
            input.addEventListener('blur', function() {
                if (!this.value) {
                    this.parentElement.classList.remove('focused');
                }
            });
        });
        
        // ==================== TABLE ENHANCEMENTS ====================
        
        // Add hover effect to table rows
        const tableRows = document.querySelectorAll('table tbody tr');
        tableRows.forEach(function(row) {
            row.style.transition = 'all 0.3s ease';
            row.addEventListener('mouseenter', function() {
                this.style.backgroundColor = 'rgba(102, 126, 234, 0.05)';
            });
            row.addEventListener('mouseleave', function() {
                this.style.backgroundColor = '';
            });
        });
        
        // ==================== CONFIRMATION DIALOGS ====================
        
        // Enhanced confirmation for delete actions
        const deleteButtons = document.querySelectorAll('input[type="submit"][value*="Delete"], button[value*="Delete"]');
        deleteButtons.forEach(function(button) {
            button.addEventListener('click', function(e) {
                const confirmMsg = 'Are you sure you want to delete this item? This action cannot be undone.';
                if (!confirm(confirmMsg)) {
                    e.preventDefault();
                    return false;
                }
            });
        });
        
        // ==================== NOTIFICATION ENHANCEMENTS ====================
        
        // Auto-hide messages after 5 seconds
        const messages = document.querySelectorAll('.messagelist li');
        messages.forEach(function(message) {
            message.style.transition = 'all 0.5s ease';
            setTimeout(function() {
                message.style.opacity = '0';
                message.style.transform = 'translateX(100%)';
                setTimeout(function() {
                    message.remove();
                }, 500);
            }, 5000);
        });
        
        // ==================== SEARCH ENHANCEMENTS ====================
        
        // Add clear button to search inputs
        const searchInputs = document.querySelectorAll('input[type="search"], input[name="q"]');
        searchInputs.forEach(function(input) {
            const clearBtn = document.createElement('button');
            clearBtn.innerHTML = '<i class="fas fa-times"></i>';
            clearBtn.className = 'search-clear-btn';
            clearBtn.style.cssText = `
                position: absolute;
                right: 10px;
                top: 50%;
                transform: translateY(-50%);
                border: none;
                background: transparent;
                color: #999;
                cursor: pointer;
                display: none;
                padding: 5px;
            `;
            
            if (input.parentElement.style.position !== 'relative') {
                input.parentElement.style.position = 'relative';
            }
            
            input.parentElement.appendChild(clearBtn);
            
            input.addEventListener('input', function() {
                if (this.value) {
                    clearBtn.style.display = 'block';
                } else {
                    clearBtn.style.display = 'none';
                }
            });
            
            clearBtn.addEventListener('click', function() {
                input.value = '';
                this.style.display = 'none';
                input.focus();
            });
        });
        
        // ==================== LOADING INDICATORS ====================
        
        // Add loading spinner to forms on submit
        const forms = document.querySelectorAll('form');
        forms.forEach(function(form) {
            form.addEventListener('submit', function() {
                const submitBtn = this.querySelector('input[type="submit"], button[type="submit"]');
                if (submitBtn) {
                    const originalText = submitBtn.value || submitBtn.textContent;
                    submitBtn.disabled = true;
                    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
                    submitBtn.style.opacity = '0.7';
                }
            });
        });
        
        // ==================== TOOLTIP INITIALIZATION ====================
        
        // Initialize Bootstrap tooltips if available
        if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
            const tooltips = document.querySelectorAll('[data-toggle="tooltip"]');
            tooltips.forEach(function(tooltip) {
                new bootstrap.Tooltip(tooltip);
            });
        }
        
        // ==================== CONSOLE LOG ====================
        
        console.log('%c🍽️ Tenderlicious Admin Panel Loaded Successfully!', 
            'color: #667eea; font-size: 16px; font-weight: bold; padding: 10px;');
        console.log('%cCustom enhancements active', 
            'color: #764ba2; font-size: 12px;');
        
    });
    
})();

// ==================== UTILITY FUNCTIONS ====================

// Format currency
function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

// Format date
function formatDate(date) {
    return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

// Show notification
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 9999;
        min-width: 300px;
        animation: slideInRight 0.5s ease;
    `;
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(notification);
    
    setTimeout(function() {
        notification.style.animation = 'slideOutRight 0.5s ease';
        setTimeout(function() {
            notification.remove();
        }, 500);
    }, 3000);
}

// Add animation keyframes
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
