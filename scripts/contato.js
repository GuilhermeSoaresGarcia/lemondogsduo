/**
 * scripts/contato.js
 * Gerenciamento e envio do formulário de contato via EmailJS.
 */

const EMAILJS_CONFIG = {
  publicKey: 'loVX1hdU7Vbt0ySxy',
  serviceId: 'service_v48nitj',
  templateId: 'template_5h156wi'
};

// Inicializa o SDK do EmailJS
if (window.emailjs && EMAILJS_CONFIG.publicKey) {
  emailjs.init({ publicKey: EMAILJS_CONFIG.publicKey });
}

function inicializarFormularioContato() {
  const contactForm = document.getElementById('contact-form');
  const contactSubmitBtn = document.getElementById('contact-submit');
  const contactFeedback = document.getElementById('contact-feedback');

  if (!contactForm) return;

  contactForm.addEventListener('submit', function (event) {
    event.preventDefault();

    contactSubmitBtn.disabled = true;
    contactSubmitBtn.classList.add('loading');
    contactFeedback.className = 'form-feedback';
    contactFeedback.textContent = '';

    emailjs.sendForm(EMAILJS_CONFIG.serviceId, EMAILJS_CONFIG.templateId, this)
      .then(() => {
        contactFeedback.className = 'form-feedback success';
        contactFeedback.textContent = 'Mensagem enviada com sucesso! Logo entraremos em contato.';
        contactForm.reset();
      })
      .catch((error) => {
        console.error('Erro EmailJS:', error);
        contactFeedback.className = 'form-feedback error';
        contactFeedback.textContent = 'Ocorreu um erro ao enviar. Tente novamente ou use nossas redes sociais.';
      })
      .finally(() => {
        contactSubmitBtn.disabled = false;
        contactSubmitBtn.classList.remove('loading');
      });
  });
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', inicializarFormularioContato);
} else {
  inicializarFormularioContato();
}
