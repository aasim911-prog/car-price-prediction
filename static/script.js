document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resultContainer = document.getElementById('result-container');
    const predictionResult = document.getElementById('prediction-result');
    const submitBtn = document.getElementById('predict-btn');
    const originalBtnText = submitBtn.innerHTML;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // UI Loading State
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';
        resultContainer.classList.add('hidden');
        resultContainer.style.opacity = '0';

        // Get Data
        const formData = new FormData(form);
        const data = {
            brand: formData.get('brand'),
            year: formData.get('year'),
            mileage: formData.get('mileage')
        };

        try {
            // Simulate Network Delay for Effect (remove in production if desired)
            await new Promise(r => setTimeout(r, 800));

            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (result.error) {
                alert('Error: ' + result.error);
            } else {
                // Animate Numbers
                resultContainer.classList.remove('hidden');
                // Trigger reflow
                void resultContainer.offsetWidth;
                resultContainer.style.opacity = '1';
                animateValue(predictionResult, 0, result.price, 1000);
            }

        } catch (error) {
            console.error('Error:', error);
            alert('An unexpected error occurred.');
        } finally {
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalBtnText;
        }
    });

    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);

            // Easing function (easeOutExpo)
            const ease = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);

            const currentVal = Math.floor(start + (end - start) * ease);
            obj.innerHTML = '$' + currentVal.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }
});
