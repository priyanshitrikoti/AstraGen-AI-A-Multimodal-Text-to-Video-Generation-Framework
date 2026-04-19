class StoryGenerator {
    constructor() {
        this.init();
    }

    init() {
        this.form = document.getElementById('generatorForm');
        this.formStep = document.getElementById('formStep');
        this.progressStep = document.getElementById('progressStep');
        this.resultStep = document.getElementById('resultStep');
        
        this.progressFill = document.getElementById('progressFill');
        this.progressText = document.getElementById('progressText');
        this.videoPlayer = document.getElementById('videoPlayer');
        this.storyTitle = document.getElementById('storyTitle');
        this.storySummary = document.getElementById('storySummary');
        this.downloadBtn = document.getElementById('downloadBtn');
        
        this.form.addEventListener('submit', this.handleGenerate.bind(this));
        document.getElementById('cancelBtn').addEventListener('click', this.cancelGeneration.bind(this));
        document.getElementById('newStoryBtn').addEventListener('click', this.newStory.bind(this));
        
        // Animate progress on load
        this.simulateProgress();
    }

    showStep(step) {
        document.querySelectorAll('.step').forEach(s => s.classList.remove('active'));
        step.classList.add('active');
    }

    async handleGenerate(e) {
        e.preventDefault();
        
        const formData = {
            prompt: document.getElementById('prompt').value,
            style: document.getElementById('style').value,
            length: document.getElementById('length').value
        };

        if (!formData.prompt.trim()) {
            alert('Please enter a story prompt!');
            return;
        }

        this.showStep(this.progressStep);
        this.updateProgress(10);

        try {
            const response = await fetch('http://localhost:8000/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });

            const result = await response.json();
            
            // Simulate real generation time
            await this.simulateGeneration(result);
            
        } catch (error) {
            console.error('Generation failed:', error);
            alert('Failed to generate video. Make sure backend is running on port 8000');
            this.showStep(this.formStep);
        }
    }

    async simulateGeneration(result) {
        let progress = 10;
        const interval = setInterval(() => {
            progress += Math.random() * 8;
            if (progress >= 95) {
                progress = 95;
                clearInterval(interval);
            }
            this.updateProgress(progress);
        }, 600);

        // Wait for "generation" to complete
        setTimeout(() => {
            clearInterval(interval);
            this.updateProgress(100);
            
            // Show result
            this.videoPlayer.src = `http://localhost:8000${result.video_url}`;
            this.storyTitle.textContent = result.story.title;
            this.storySummary.textContent = result.story.summary;
            this.downloadBtn.href = `http://localhost:8000${result.video_url}`;
            
            setTimeout(() => this.showStep(this.resultStep), 1000);
        }, 3500);
    }

    updateProgress(percent) {
        this.progressFill.style.width = percent + '%';
        this.progressText.textContent = Math.round(percent) + '%';
    }

    cancelGeneration() {
        this.showStep(this.formStep);
        this.updateProgress(0);
    }

    newStory() {
        this.showStep(this.formStep);
        this.form.reset();
        this.videoPlayer.src = '';
    }
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    new StoryGenerator();
});