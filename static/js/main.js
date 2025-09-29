// Основной JavaScript файл для сайта тестирования

document.addEventListener('DOMContentLoaded', function() {
    // Инициализация tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Автоматическое скрытие алертов через 5 секунд
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Обработка форм с валидацией
    const forms = document.querySelectorAll('.needs-validation');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // AJAX функции для тестирования
    window.testAjax = {
        // Простой GET запрос
        getData: function(url, callback) {
            fetch(url)
                .then(response => response.json())
                .then(data => callback(null, data))
                .catch(error => callback(error, null));
        },

        // POST запрос с данными
        postData: function(url, data, callback) {
            fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => callback(null, data))
            .catch(error => callback(error, null));
        },

        // Загрузка с индикатором
        loadWithSpinner: function(elementId, url) {
            const element = document.getElementById(elementId);
            if (!element) return;

            element.innerHTML = '<div class="loading"></div> Загрузка...';
            
            fetch(url)
                .then(response => response.json())
                .then(data => {
                    element.innerHTML = JSON.stringify(data, null, 2);
                })
                .catch(error => {
                    element.innerHTML = 'Ошибка: ' + error.message;
                });
        }
    };

    // Функции для тестирования валидации
    window.testValidation = {
        // Тест email валидации
        testEmail: function(email) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            return emailRegex.test(email);
        },

        // Тест пароля
        testPassword: function(password) {
            const minLength = 6;
            const hasUpperCase = /[A-Z]/.test(password);
            const hasLowerCase = /[a-z]/.test(password);
            const hasNumbers = /\d/.test(password);
            
            return {
                length: password.length >= minLength,
                hasUpperCase: hasUpperCase,
                hasLowerCase: hasLowerCase,
                hasNumbers: hasNumbers,
                isValid: password.length >= minLength && hasUpperCase && hasLowerCase && hasNumbers
            };
        },

        // Тест телефона
        testPhone: function(phone) {
            const phoneRegex = /^[\+]?[1-9][\d]{0,15}$/;
            return phoneRegex.test(phone.replace(/[\s\-\(\)]/g, ''));
        }
    };

    // Функции для тестирования UI
    window.testUI = {
        // Показать модальное окно
        showModal: function(modalId) {
            const modal = new bootstrap.Modal(document.getElementById(modalId));
            modal.show();
        },

        // Скрыть модальное окно
        hideModal: function(modalId) {
            const modal = bootstrap.Modal.getInstance(document.getElementById(modalId));
            if (modal) {
                modal.hide();
            }
        },

        // Показать уведомление
        showNotification: function(message, type = 'info') {
            const alertDiv = document.createElement('div');
            alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
            alertDiv.innerHTML = `
                ${message}
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            `;
            
            const container = document.querySelector('.container');
            container.insertBefore(alertDiv, container.firstChild);
            
            // Автоматически скрыть через 5 секунд
            setTimeout(() => {
                const bsAlert = new bootstrap.Alert(alertDiv);
                bsAlert.close();
            }, 5000);
        },

        // Анимация загрузки
        showLoading: function(elementId) {
            const element = document.getElementById(elementId);
            if (element) {
                element.innerHTML = '<div class="loading"></div> Загрузка...';
            }
        },

        // Скрыть загрузку
        hideLoading: function(elementId, content = '') {
            const element = document.getElementById(elementId);
            if (element) {
                element.innerHTML = content;
            }
        }
    };

    // Обработчики для кнопок тестирования
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('test-btn')) {
            const testType = e.target.dataset.test;
            runTest(testType);
        }
    });

    // Функция запуска тестов
    function runTest(testType) {
        switch(testType) {
            case 'ajax':
                testAjax.getData('/api/test-data', function(error, data) {
                    if (error) {
                        testUI.showNotification('Ошибка AJAX запроса: ' + error.message, 'danger');
                    } else {
                        testUI.showNotification('AJAX запрос выполнен успешно!', 'success');
                        console.log('AJAX данные:', data);
                    }
                });
                break;
            case 'validation':
                const email = document.getElementById('test-email')?.value;
                if (email) {
                    const isValid = testValidation.testEmail(email);
                    testUI.showNotification(
                        `Email ${isValid ? 'валиден' : 'невалиден'}: ${email}`, 
                        isValid ? 'success' : 'warning'
                    );
                }
                break;
            case 'modal':
                testUI.showModal('testModal');
                break;
            case 'notification':
                testUI.showNotification('Это тестовое уведомление!', 'info');
                break;
        }
    }

    // Обработка ошибок JavaScript
    window.addEventListener('error', function(e) {
        console.error('JavaScript ошибка:', e.error);
        testUI.showNotification('Произошла JavaScript ошибка: ' + e.message, 'danger');
    });

    // Обработка необработанных промисов
    window.addEventListener('unhandledrejection', function(e) {
        console.error('Необработанное отклонение промиса:', e.reason);
        testUI.showNotification('Ошибка промиса: ' + e.reason, 'danger');
    });
});
