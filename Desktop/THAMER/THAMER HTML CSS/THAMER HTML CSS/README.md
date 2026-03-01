# TM-Shop - Boutique de Vêtements pour Hommes

## 🎉 Nouvelles Fonctionnalités Ajoutées

### 🛒 Système de Panier d'Achat
- **Panier interactif** : Ajoutez des produits depuis la page d'accueil
- **Gestion dynamique** : Modifier les quantités, supprimer des articles
- **Persistance** : Le panier est sauvegardé dans le navigateur (localStorage)
- **Badge de compteur** : Affiche le nombre d'articles dans le panier
- **Modal élégant** : Interface moderne pour consulter le panier
- **Bouton panier** : Disponible sur toutes les pages

### 🏠 Page d'Accueil Améliorée
- **Hero Section** : Grande bannière animée avec titre et bouton
- **Section Promotions** : 6 produits en promotion avec badges de réduction
- **Boutons "Ajouter au panier"** : Sur chaque produit en promo
- **Section Catégories** : 4 catégories avec effets hover élégants
- **Animations** : Effets de parallaxe et animations au scroll

### 🎨 Design et Animations
- **Animations CSS3** : 
  - Effet shine sur le hero
  - Pulse sur les badges promo
  - Fade-in et scale au scroll
  - Hover effects sur tous les éléments
- **Thème cohérent** : Dégradés verts et bleus
- **Responsive** : Adapté pour mobile et tablette
- **Scrollbar personnalisée** : Design moderne

### 🔐 Pages d'Authentification
- **login.html** : Page de connexion avec validation
- **signup.html** : Page d'inscription avec vérification
- **Design moderne** : Formulaires élégants et animés

### ⭐ Page Reviews Optimisée
- **Affichage des avis** : Cards avec avatars et étoiles
- **Formulaire amélioré** : Interface intuitive
- **Design attrayant** : Mise en page moderne

### 📱 Navigation Complète
- Boutons Connexion et Inscription sur toutes les pages
- Bouton Panier avec compteur d'articles
- Menu responsive pour mobile

## 🚀 Comment Utiliser

### Ajouter un Produit au Panier
1. Cliquez sur "Ajouter au panier" sous un produit
2. Une notification confirmera l'ajout
3. Le compteur du panier se mettra à jour

### Consulter le Panier
1. Cliquez sur le bouton panier (🛒) dans la navigation
2. Visualisez vos articles
3. Modifiez les quantités avec + et -
4. Supprimez des articles avec l'icône poubelle

### Commander
1. Ouvrez le panier
2. Vérifiez vos articles
3. Cliquez sur "Commander"
4. Vous serez redirigé vers la page de commande

## 📁 Structure des Fichiers

```
THAMER HTML CSS/
├── index.html          # Page d'accueil avec promotions
├── login.html          # Page de connexion
├── signup.html         # Page d'inscription
├── nouveates.html      # Page nouveautés (non modifiée)
├── vetements.html      # Catalogue de vêtements
├── reviews.html        # Page avis clients
├── info.html           # Informations boutique
├── styles.css          # Tous les styles CSS
├── cart.js             # Système de panier JavaScript
└── images/             # Dossier des images
```

## 🎨 Palette de Couleurs

- **Vert Principal** : #1abc9c (Boutons, accents)
- **Vert Foncé** : #16a085 (Hover)
- **Bleu** : #3498db (Boutons secondaires)
- **Rouge** : #e74c3c (Prix promo, badges)
- **Gris Foncé** : #2c3e50 (Navigation, texte)
- **Orange** : #f39c12 (Badges HOT)

## ⚡ Fonctionnalités JavaScript

### cart.js
- `addToCart(name, price, image)` - Ajoute un produit
- `openCart()` - Ouvre le modal panier
- `closeCart()` - Ferme le modal
- `updateQuantity(index, change)` - Modifie quantité
- `removeFromCart(index)` - Supprime un article
- `clearCart()` - Vide le panier
- `checkout()` - Redirige vers commande
- `showNotification(message)` - Affiche notification

### Animations au Scroll
- Les éléments apparaissent avec effet fade-in
- Utilise IntersectionObserver pour performance optimale

## 📱 Responsive Design

### Mobile (< 768px)
- Navigation en colonne
- Grille produits en 1 colonne
- Hero section réduit
- Panier adapté

### Tablette (768px - 1024px)
- Grille produits en 2 colonnes
- Navigation flexible

### Desktop (> 1024px)
- Grille produits en 3+ colonnes
- Toutes les fonctionnalités

## 🔧 Technologies Utilisées

- **HTML5** : Structure sémantique
- **CSS3** : Animations, gradients, flexbox, grid
- **JavaScript ES6** : Fonctions modernes, localStorage
- **LocalStorage** : Persistance du panier

## 📝 Notes Importantes

1. Le panier est sauvegardé localement dans le navigateur
2. Les animations sont optimisées pour les performances
3. Le design est entièrement responsive
4. Toutes les pages sont interconnectées

## 🎯 Prochaines Améliorations Possibles

- Système de paiement intégré
- Backend pour gestion des commandes
- Système de wishlist
- Filtres de produits
- Recherche de produits
- Comptes utilisateurs avec historique

---

**Développé avec ❤️ pour TM-Shop**
