(() => {
  const form = document.getElementById('quizForm');
  if (!form) return;
  const slides = [...document.querySelectorAll('.question-slide')];
  const nav = [...document.querySelectorAll('.nav-number')];
  const prev = document.getElementById('prevBtn');
  const next = document.getElementById('nextBtn');
  const finish = document.getElementById('finishBtn');
  const count = document.getElementById('questionCount');
  const progressText = document.getElementById('progressText');
  const progressBar = document.getElementById('progressBar');
  const timer = document.getElementById('timer');
  const modal = document.getElementById('finishModal');
  let current = 0;
  const answered = new Set();
  const total = slides.length;
  const updateAnswered = () => {
    slides.forEach((slide, i) => {
      if (slide.querySelector('input[type=radio]:checked')) answered.add(i);
      else answered.delete(i);
      nav[i].classList.toggle('answered', answered.has(i));
    });
    progressText.textContent = `${answered.size}/${total}`;
    progressBar.style.width = `${total ? answered.size / total * 100 : 0}%`;
  };
  const show = (index) => {
    current = Math.max(0, Math.min(index, total - 1));
    slides.forEach((slide, i) => slide.classList.toggle('hidden', i !== current));
    nav.forEach((button, i) => button.classList.toggle('current', i === current));
    count.textContent = `ВОПРОС ${String(current + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
    prev.disabled = current === 0;
    next.classList.toggle('hidden', current === total - 1);
    finish.classList.toggle('hidden', current !== total - 1);
  };
  nav.forEach((button, i) => button.addEventListener('click', () => show(i)));
  slides.forEach(slide => slide.addEventListener('change', updateAnswered));
  prev.addEventListener('click', () => show(current - 1));
  next.addEventListener('click', () => show(current + 1));
  finish.addEventListener('click', () => { updateAnswered(); modal.classList.remove('hidden'); });
  document.getElementById('cancelFinish').addEventListener('click', () => modal.classList.add('hidden'));
  document.getElementById('confirmFinish').addEventListener('click', () => form.submit());
  form.addEventListener('submit', () => { finish.disabled = true; finish.textContent = 'Отправка…'; });
  show(0); updateAnswered();
  let seconds = Number(timer.dataset.seconds || 0);
  const tick = () => {
    const m = Math.floor(seconds / 60), s = seconds % 60;
    timer.textContent = `${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;
    if (seconds <= 0) { form.submit(); return; }
    seconds -= 1;
  };
  tick(); setInterval(tick, 1000);
})();
