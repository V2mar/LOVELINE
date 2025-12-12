import React from 'react';
import { Link } from 'react-router-dom';
import { Instagram, Facebook, Youtube } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-primary-pink">
      <div className="container-elegant py-16">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-12">
          {/* Brand */}
          <div className="col-span-1">
            <h3 className="text-2xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
              L'Éclat Doux
            </h3>
            <p className="text-sm text-charcoal/80 leading-relaxed mb-6">
              Cosmétiques premium pour sublimer votre beauté naturelle. Bio, vegan, made with love.
            </p>
            <div className="flex space-x-4">
              <a href="https://instagram.com" target="_blank" rel="noopener noreferrer" className="text-charcoal hover:text-gold transition-colors">
                <Instagram className="h-5 w-5" />
              </a>
              <a href="https://facebook.com" target="_blank" rel="noopener noreferrer" className="text-charcoal hover:text-gold transition-colors">
                <Facebook className="h-5 w-5" />
              </a>
              <a href="https://youtube.com" target="_blank" rel="noopener noreferrer" className="text-charcoal hover:text-gold transition-colors">
                <Youtube className="h-5 w-5" />
              </a>
            </div>
          </div>

          {/* Shop */}
          <div>
            <h4 className="text-sm uppercase tracking-widest font-semibold mb-4">Boutique</h4>
            <ul className="space-y-3">
              <li><Link to="/boutique" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Tous les produits</Link></li>
              <li><Link to="/categorie/cils-regard" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Cils & Regard</Link></li>
              <li><Link to="/categorie/soins-visage" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Soins Visage</Link></li>
              <li><Link to="/categorie/masques-gommages" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Masques</Link></li>
            </ul>
          </div>

          {/* Customer Service */}
          <div>
            <h4 className="text-sm uppercase tracking-widest font-semibold mb-4">Service Client</h4>
            <ul className="space-y-3">
              <li><Link to="/compte" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Mon Compte</Link></li>
              <li><a href="mailto:contact@eclat-doux.com" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Contact</a></li>
              <li><Link to="/cgv" className="text-sm text-charcoal/80 hover:text-gold transition-colors">CGV</Link></li>
              <li><Link to="/mentions-legales" className="text-sm text-charcoal/80 hover:text-gold transition-colors">Mentions Légales</Link></li>
            </ul>
          </div>

          {/* Newsletter */}
          <div>
            <h4 className="text-sm uppercase tracking-widest font-semibold mb-4">Newsletter</h4>
            <p className="text-sm text-charcoal/80 mb-4">
              Recevez nos offres exclusives et conseils beauté.
            </p>
            <form className="flex">
              <input
                type="email"
                placeholder="Votre email"
                className="flex-1 px-4 py-3 rounded-l-full border border-r-0 border-neutral-200 focus:border-gold focus:outline-none text-sm"
              />
              <button
                type="submit"
                className="px-6 py-3 bg-charcoal text-white rounded-r-full hover:bg-charcoal-dark transition-colors text-sm uppercase tracking-wider"
              >
                OK
              </button>
            </form>
          </div>
        </div>

        <div className="border-t border-charcoal/10 mt-12 pt-8 flex flex-col md:flex-row justify-between items-center">
          <p className="text-sm text-charcoal/60">
            © 2025 L'Éclat Doux. Tous droits réservés.
          </p>
          <div className="flex space-x-6 mt-4 md:mt-0">
            <Link to="/confidentialite" className="text-sm text-charcoal/60 hover:text-gold transition-colors">
              Politique de confidentialité
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
