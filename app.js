// ============================================
// LOW QUALITY MEME GENERATOR - JavaScript
// ============================================

// DOM Elements
const uploadZone = document.getElementById('uploadZone');
const fileInput = document.getElementById('fileInput');
const fileInfo = document.getElementById('fileInfo');
const previewSection = document.getElementById('previewSection');
const videoPreview = document.getElementById('videoPreview');
const processBtn = document.getElementById('processBtn');
const progressSection = document.getElementById('progressSection');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const loaderEmoji = document.getElementById('loaderEmoji');
const resultSection = document.getElementById('resultSection');
const resultVideo = document.getElementById('resultVideo');
const downloadLink = document.getElementById('downloadLink');

// Mode Elements
const normalMode = document.getElementById('normalMode');
const extremeMode = document.getElementById('extremeMode');
const extremeControls = document.getElementById('extremeControls');
const extremeEffects = document.querySelectorAll('.extreme-only');

// Slider Elements
const fpsSlider = document.getElementById('fpsSlider');
const resolutionSlider = document.getElementById('resolutionSlider');
const bitrateSlider = document.getElementById('bitrateSlider');
const audioBitrateSlider = document.getElementById('audioBitrateSlider');
const chaosSlider = document.getElementById('chaosSlider');

// Checkbox Elements
const deepFryCheckbox = document.getElementById('deepFry');
const bassBoostCheckbox = document.getElementById('bassBoost');
const earrapeCheckbox = document.getElementById('earrape');
const speedChangeCheckbox = document.getElementById('speedChange');

// Value Displays
const fpsValue = document.getElementById('fpsValue');
const resolutionValue = document.getElementById('resolutionValue');
const bitrateValue = document.getElementById('bitrateValue');
const audioBitrateValue = document.getElementById('audioBitrateValue');
const chaosValue = document.getElementById('chaosValue');

// State
let selectedFile = null;
let currentMode = 'normal';

// Processing emojis for animation
const processingEmojis = ['🗿', '💀', '🔥', '✨', '⚡'];
let emojiIndex = 0;

// ============================================
// MODE SWITCHING
// ============================================
normalMode.addEventListener('click', () => switchMode('normal'));
extremeMode.addEventListener('click', () => switchMode('extreme'));

function switchMode(mode) {
    currentMode = mode;

    // Update UI
    normalMode.classList.toggle('active', mode === 'normal');
    extremeMode.classList.toggle('active', mode === 'extreme');

    // Toggle extreme controls and effects
    extremeControls.style.display = mode === 'extreme' ? 'block' : 'none';
    extremeEffects.forEach(el => {
        el.style.display = mode === 'extreme' ? 'flex' : 'none';
    });

    // Body class for global styling
    document.body.classList.toggle('extreme-mode', mode === 'extreme');

    // Adjust default values for extreme mode
    if (mode === 'extreme') {
        fpsSlider.value = 8;
        resolutionSlider.value = 20;
        bitrateSlider.value = 50;
        audioBitrateSlider.value = 16;
        updateSliderDisplays();
    } else {
        fpsSlider.value = 15;
        resolutionSlider.value = 50;
        bitrateSlider.value = 200;
        audioBitrateSlider.value = 32;
        updateSliderDisplays();
    }
}

function updateSliderDisplays() {
    fpsValue.textContent = fpsSlider.value;
    resolutionValue.textContent = resolutionSlider.value + '%';
    bitrateValue.textContent = bitrateSlider.value + ' kbps';
    audioBitrateValue.textContent = audioBitrateSlider.value + ' kbps';
}

// ============================================
// SLIDER UPDATES
// ============================================
fpsSlider.addEventListener('input', () => {
    fpsValue.textContent = fpsSlider.value;
});

resolutionSlider.addEventListener('input', () => {
    resolutionValue.textContent = resolutionSlider.value + '%';
});

bitrateSlider.addEventListener('input', () => {
    bitrateValue.textContent = bitrateSlider.value + ' kbps';
});

audioBitrateSlider.addEventListener('input', () => {
    audioBitrateValue.textContent = audioBitrateSlider.value + ' kbps';
});

chaosSlider.addEventListener('input', () => {
    chaosValue.textContent = chaosSlider.value + '%';
});

// ============================================
// FILE UPLOAD HANDLING
// ============================================
uploadZone.addEventListener('click', () => fileInput.click());

uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.classList.add('dragover');
});

uploadZone.addEventListener('dragleave', () => {
    uploadZone.classList.remove('dragover');
});

uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.classList.remove('dragover');
    const files = e.dataTransfer.files;
    if (files.length > 0 && files[0].type.startsWith('video/')) {
        handleFile(files[0]);
    }
});

fileInput.addEventListener('change', () => {
    if (fileInput.files.length > 0) {
        handleFile(fileInput.files[0]);
    }
});

function handleFile(file) {
    selectedFile = file;
    fileInfo.textContent = `✅ ${file.name} (${formatSize(file.size)})`;
    fileInfo.classList.add('visible');

    // Show preview
    const url = URL.createObjectURL(file);
    videoPreview.src = url;
    previewSection.style.display = 'block';

    // Enable process button
    processBtn.disabled = false;

    // Hide previous result
    resultSection.style.display = 'none';

    // Scroll to preview
    previewSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function formatSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

// ============================================
// PROCESS VIDEO
// ============================================
processBtn.addEventListener('click', processVideo);

async function processVideo() {
    if (!selectedFile) return;

    // Get settings
    const settings = {
        mode: currentMode,
        fps: parseInt(fpsSlider.value),
        resolution: parseInt(resolutionSlider.value),
        bitrate: parseInt(bitrateSlider.value),
        audioBitrate: parseInt(audioBitrateSlider.value),
        deepFry: deepFryCheckbox.checked,
        // Extreme mode settings
        bassBoost: currentMode === 'extreme' && bassBoostCheckbox.checked,
        earrape: currentMode === 'extreme' && earrapeCheckbox.checked,
        speedChange: currentMode === 'extreme' && speedChangeCheckbox.checked,
        chaosLevel: currentMode === 'extreme' ? parseInt(chaosSlider.value) : 0
    };

    // Show progress
    progressSection.style.display = 'block';
    resultSection.style.display = 'none';
    processBtn.disabled = true;
    processBtn.classList.add('processing');

    // Start emoji animation
    const emojiInterval = setInterval(() => {
        emojiIndex = (emojiIndex + 1) % processingEmojis.length;
        loaderEmoji.textContent = processingEmojis[emojiIndex];
    }, 300);

    // Create form data
    const formData = new FormData();
    formData.append('video', selectedFile);
    formData.append('settings', JSON.stringify(settings));

    try {
        updateProgress(10, 'Video yükleniyor...');

        const response = await fetch('/process', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error('İşleme hatası');
        }

        updateProgress(50, currentMode === 'extreme' ? '💀 Extreme işlem yapılıyor...' : 'FFmpeg işliyor...');

        const result = await response.json();

        if (result.success) {
            updateProgress(100, 'Tamamlandı!');

            // Show result
            setTimeout(() => {
                clearInterval(emojiInterval);
                progressSection.style.display = 'none';
                resultSection.style.display = 'block';
                resultVideo.src = result.outputUrl;
                downloadLink.href = result.outputUrl;
                downloadLink.download = (currentMode === 'extreme' ? 'extreme_' : 'meme_') + selectedFile.name;

                // Scroll to result
                resultSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }, 500);
        } else {
            throw new Error(result.error || 'Bilinmeyen hata');
        }
    } catch (error) {
        clearInterval(emojiInterval);
        updateProgress(0, '❌ Hata: ' + error.message);
        loaderEmoji.textContent = '❌';
        console.error('Processing error:', error);
    } finally {
        processBtn.disabled = false;
        processBtn.classList.remove('processing');
    }
}

function updateProgress(percent, text) {
    progressFill.style.width = percent + '%';
    progressText.textContent = text;
}

// ============================================
// INITIALIZATION
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    // Set initial slider values
    updateSliderDisplays();

    console.log('🗿 Low Quality Meme Generator loaded!');
});
