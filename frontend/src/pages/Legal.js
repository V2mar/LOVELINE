import React from 'react';

const Legal = ({ page }) => {
  const content = {
    mentions: {
      title: 'Mentions Légales',
      sections: [
        {
          title: 'Éditeur du site',
          content: "L'Éclat Doux - Cosmétiques Premium\nSAS au capital de 50 000€\nSiège social : 12 rue de la Beauté, 75001 Paris\nSIRET : 123 456 789 00012\nTVA intracommunautaire : FR12 123456789"
        }
      ]
    },
    cgv: {
      title: 'Conditions Générales de Vente',
      sections: [
        {
          title: 'Article 1 - Objet',
          content: "Les présentes conditions générales de vente s'appliquent à toutes les ventes conclues sur le site Internet L'Éclat Doux."
        },
        {
          title: 'Article 2 - Prix',
          content: 'Les prix sont indiqués en euros TTC. Le vendeur se réserve le droit de modifier ses prix à tout moment.'
        }
      ]
    },
    privacy: {
      title: 'Politique de Confidentialité',
      sections: [
        {
          title: 'Collecte des données',
          content: "Nous collectons uniquement les données nécessaires au traitement de vos commandes : nom, prénom, email, adresse de livraison."
        },
        {
          title: 'Utilisation des données',
          content: 'Vos données sont utilisées exclusivement pour le traitement de vos commandes et ne sont jamais cédées à des tiers.'
        }
      ]
    }
  };

  const pageContent = content[page] || content.mentions;

  return (
    <div className="min-h-screen bg-neutral-50">
      <div className="container-elegant py-16">
        <h1 className="text-4xl mb-12" style={{ fontFamily: 'Playfair Display, serif' }}>
          {pageContent.title}
        </h1>
        <div className="bg-white rounded-2xl p-12 max-w-4xl">
          {pageContent.sections.map((section, idx) => (
            <div key={idx} className="mb-8 last:mb-0">
              <h2 className="text-2xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
                {section.title}
              </h2>
              <p className="text-charcoal/80 leading-relaxed whitespace-pre-line">
                {section.content}
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Legal;
