// Official Vedic Bookstore Catalog from HKM Book Store
var BOOKS_DATA = [
  // 1. Advanced IV Combo (English) - 17215
  {
    id: 'hkm-17215',
    sku: 'ADV4-EN',
    title: 'Advanced IV Combo (English)',
    subtitle: 'Nectar of Devotion; Sri Isopanishad; Nectar of Instruction; Teachings of Queen Kunti',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Advanced',
    language: 'English',
    originalPrice: 460,
    price: 399,
    discountPercent: 13,
    rating: 5.0,
    reviewCount: 142,
    pages: 920,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-01-2',
    coverImage: 'images/book-covers/advanced-iv-combo.png',
    coverColor: '#5c242e',
    spineColor: '#3c141c',
    description: 'A curated advanced spiritual reading collection covering devotional service, the teachings of the Upanishads, practical devotional instruction, and Queen Kunti\'s prayers. Combo regular price ₹460; discounted sale price ₹399.',
    whatYouWillLearn: [
      'The 64 regulatory principles of Vaidhi-bhakti leading to spontaneous divine love (Raganuga)',
      'The principle of Isavasya: seeing the divine presence in every element of the universe',
      'The foundational six practices that enhance spiritual determination and the six that destroy it',
      'How Queen Kunti embraced adversity as the ultimate catalyst for unbroken remembrance of Krishna'
    ],
    includedBooks: [
      { title: 'The Nectar of Devotion', author: 'Srila Prabhupada', pages: 410, value: 160 },
      { title: 'Sri Isopanishad', author: 'Srila Prabhupada', pages: 160, value: 90 },
      { title: 'The Nectar of Instruction', author: 'Srila Prabhupada', pages: 120, value: 80 },
      { title: 'Teachings of Queen Kunti', author: 'Srila Prabhupada', pages: 230, value: 130 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Nectar of Devotion: Characteristics of Pure Devotional Service',
        pages: [
          {
            pageNumber: 1,
            title: 'Klesaghni: Immediate Relief from Material Distress',
            content: 'Pure devotional service in Krishna consciousness immediately brings about relief from all kinds of material distress. Material distress arises from our past sinful activities, the seeds of desire, and primeval ignorance. As soon as one takes to chanting the holy names, the seed of ignorance is scorched.'
          },
          {
            pageNumber: 2,
            title: 'Subhada: All-Auspiciousness Everywhere',
            content: 'Devotional service bestows all good qualities upon the practitioner. A devotee automatically develops all godly attributes: truthfulness, compassion, gravity, forbearance, and universal friendship toward all living beings.'
          }
        ]
      }
    ],
    tags: ['Combo', 'Advanced', 'Philosophy', 'Bhakti', 'Bestseller'],
    isBestSeller: true
  },

  // 2. Advanced III Combo (English) - 17216
  {
    id: 'hkm-17216',
    sku: 'ADV3-EN',
    title: 'Advanced III Combo (English)',
    subtitle: 'Bhagavad Gita - As It Is; Teachings of Lord Chaitanya; Beyond Illusion and Doubt',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Advanced',
    language: 'English',
    originalPrice: 680,
    price: 599,
    discountPercent: 12,
    rating: 4.9,
    reviewCount: 218,
    pages: 1450,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-02-9',
    coverImage: 'images/book-covers/advanced-iii-combo.png',
    coverColor: '#1e3a5f',
    spineColor: '#12253f',
    description: 'A spiritual collection introducing the wisdom of the Bhagavad-gita, the teachings of Lord Chaitanya, and reflections on transcending illusion and doubt. Regular price ₹680; sale price ₹599.',
    whatYouWillLearn: [
      'The foundational ontological distinction between the eternal soul (atma) and material embodiment',
      'The esoteric theology of Achintya-bhedabheda-tattva (inconceivable simultaneous oneness and difference)',
      'Comparative Vedic critiques of Kant, Plato, Schopenhauer, Marx, and Kierkegaard',
      'The Yugadharma: Harinama Sankirtana as the highest universal meditation for the modern age'
    ],
    includedBooks: [
      { title: 'Bhagavad Gita - As It Is', author: 'Srila Prabhupada', pages: 900, value: 395 },
      { title: 'Teachings of Lord Chaitanya', author: 'Srila Prabhupada', pages: 360, value: 160 },
      { title: 'Beyond Illusion and Doubt', author: 'Srila Prabhupada', pages: 190, value: 125 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Bhagavad Gita: The Eternal Soul',
        pages: [
          {
            pageNumber: 42,
            title: 'Chapter 2, Verse 20',
            content: 'na jayate mriyate va kadacin / nayam bhutva bhavita va na bhuyah: For the soul there is neither birth nor death at any time. He has not come into being, does not come into being, and will not come into being. He is unborn, eternal, ever-existing and primeval. He is not slain when the body is slain.'
          }
        ]
      }
    ],
    tags: ['Combo', 'Bhagavad Gita', 'Philosophy', 'Chaitanya', 'Bestseller'],
    isBestSeller: true
  },

  // 3. Advanced II Combo (English) - 17217
  {
    id: 'hkm-17217',
    sku: 'ADV2-EN',
    title: 'Advanced II Combo (English)',
    subtitle: 'Krishna: Supreme Personality; Teachings of Lord Kapila; Journey of Self Discovery',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Advanced',
    language: 'English',
    originalPrice: 720,
    price: 649,
    discountPercent: 10,
    rating: 4.9,
    reviewCount: 165,
    pages: 1280,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-03-6',
    coverImage: 'images/book-covers/advanced-ii-combo.png',
    coverColor: '#2b5138',
    spineColor: '#173020',
    description: 'A collection exploring Krishna\'s pastimes and identity, the teachings of Lord Kapila, and practical questions of spiritual self-discovery. Regular price ₹720; sale price ₹649.',
    whatYouWillLearn: [
      'The divine sweet pastimes (Madhurya-lila) of Lord Krishna in the pastoral groves of Vraja',
      'The 24 material elements and the transcendental 25th element (the soul) according to authentic Vedic Sankhya',
      'How the mind becomes either the living entity\'s greatest friend or worst enemy',
      'Practical answers to existential questions concerning karma, ecology, and societal well-being'
    ],
    includedBooks: [
      { title: 'Krishna: The Supreme Personality of Godhead', author: 'Srila Prabhupada', pages: 740, value: 390 },
      { title: 'Teachings of Lord Kapila', author: 'Srila Prabhupada', pages: 310, value: 180 },
      { title: 'Journey of Self Discovery', author: 'Srila Prabhupada', pages: 230, value: 150 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Krishna Book: The Advent of Lord Krishna',
        pages: [
          {
            pageNumber: 15,
            title: 'The Dark Dungeon of Kamsa',
            content: 'When the auspicious constellation of Rohini was dominant, Lord Sri Krishna, the Supreme Personality of Godhead, appeared as the son of Vasudeva and Devaki. At that time, across the entire universe, all seasons became peaceful, the stars shone with gentle luminosity, and sweet musical vibrations sounded from the heavens.'
          }
        ]
      }
    ],
    tags: ['Combo', 'Krishna', 'Sankhya', 'Advanced'],
    isNewArrival: true
  },

  // 4. Advanced I Combo (English) - 17218
  {
    id: 'hkm-17218',
    sku: 'ADV1-EN',
    title: 'Advanced I Combo (English)',
    subtitle: 'The Science of Self-Realization; Coming Back; Raja Vidya',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Advanced',
    language: 'English',
    originalPrice: 370,
    price: 299,
    discountPercent: 19,
    rating: 4.8,
    reviewCount: 312,
    pages: 680,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-04-3',
    coverImage: 'images/book-covers/advanced-i-combo.png',
    coverColor: '#b85d19',
    spineColor: '#803c0b',
    description: 'A foundational collection on self-realization, reincarnation, and the king of knowledge, based on the teachings of A. C. Bhaktivedanta Swami Prabhupada. Regular price ₹370; sale price ₹299.',
    whatYouWillLearn: [
      'Conversations with philosophers, BBC journalists, and scholars on the scientific validity of consciousness',
      'The subtle body (mind, intelligence, false ego) and its role in carrying the soul to its next birth',
      'The direct perception of spiritual truth through the process of devotional hearing',
      'How to maintain spiritual equilibrium amidst urban industrial pressures'
    ],
    includedBooks: [
      { title: 'The Science of Self-Realization', author: 'Srila Prabhupada', pages: 390, value: 190 },
      { title: 'Coming Back', author: 'Srila Prabhupada', pages: 150, value: 90 },
      { title: 'Raja Vidya', author: 'Srila Prabhupada', pages: 140, value: 90 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Science of Self-Realization: Learning the Science of the Soul',
        pages: [
          {
            pageNumber: 28,
            title: 'Dialogue with John Lennon and Yoko Ono',
            content: 'Srila Prabhupada: "Whatever we do in this material world is temporary. But if we awaken our spiritual consciousness, that is eternal. The first step is to know who I am. Am I this body, or am I something else?"'
          }
        ]
      }
    ],
    tags: ['Combo', 'Reincarnation', 'Foundational', 'Bestseller'],
    isBestSeller: true
  },

  // 5. Beginner IV Combo (English) - 17219
  {
    id: 'hkm-17219',
    sku: 'BEG4-EN',
    title: 'Beginner IV Combo (English)',
    subtitle: 'The Topmost Yoga System; Life Comes from Life; A Second Chance; Elevation to Krishna Consciousness',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Beginner',
    language: 'English',
    originalPrice: 350,
    price: 299,
    discountPercent: 15,
    rating: 4.8,
    reviewCount: 198,
    pages: 620,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-05-0',
    coverImage: 'images/book-covers/beginner-iv-combo.png',
    coverColor: '#8a481d',
    spineColor: '#5c2d0e',
    description: 'A beginner-friendly collection introducing Krishna consciousness, life\'s spiritual origins, near-death experiences, and the path to higher consciousness. Regular price ₹350; sale price ₹299.',
    whatYouWillLearn: [
      'Why Bhakti-yoga is described in the Gita as the crown of all yogic paths (Ashtanga, Jnana, Karma)',
      'The logical and mathematical fallacies of chemical evolution: life proceeds only from life',
      'The near-death experience and the psychological moment of death explained via the Srimad Bhagavatam',
      'Daily morning practices for spiritual elevation and mental clarity'
    ],
    includedBooks: [
      { title: 'The Topmost Yoga System', author: 'Srila Prabhupada', pages: 150, value: 80 },
      { title: 'Life Comes from Life', author: 'Srila Prabhupada', pages: 160, value: 90 },
      { title: 'A Second Chance', author: 'Srila Prabhupada', pages: 180, value: 100 },
      { title: 'Elevation to Krishna Consciousness', author: 'Srila Prabhupada', pages: 130, value: 80 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Topmost Yoga: Yoga for the Modern Age',
        pages: [
          {
            pageNumber: 12,
            title: 'Controlling the Mind',
            content: 'Arjuna said to Krishna: "The mind is restless, turbulent, obstinate and very strong, O Krishna, and to subdue it seems to me more difficult than controlling the wind." The Lord replied that by suitable practice and detachment, the mind can surely be brought under control.'
          }
        ]
      }
    ],
    tags: ['Combo', 'Beginner', 'Yoga', 'Near Death'],
    isNewArrival: true
  },

  // 6. Beginner III Combo (English) - 17220
  {
    id: 'hkm-17220',
    sku: 'BEG3-EN',
    title: 'Beginner III Combo (English)',
    subtitle: 'The Path of Perfection; The Perfection of Yoga; Perfect Questions Perfect Answers; Easy Journey to Other Planets',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Beginner',
    language: 'English',
    originalPrice: 370,
    price: 249,
    discountPercent: 33,
    rating: 4.9,
    reviewCount: 280,
    pages: 580,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-06-7',
    coverImage: 'images/book-covers/beginner-iii-combo.png',
    coverColor: '#1a434c',
    spineColor: '#102b31',
    description: 'A beginner collection exploring yoga, spiritual questions and answers, the path of perfection, and Vedic perspectives on higher worlds. Regular price ₹370; sale price ₹249.',
    whatYouWillLearn: [
      'The difference between material space travel through mechanical craft and anti-material transit through consciousness',
      'The 8 limbs of Patanjali yoga contrasted with modern physical exercises',
      'Conversations between Peace Corps volunteer Bob Cohen and Srila Prabhupada',
      'Attaining unshakeable inner peace through genuine Vedic meditation'
    ],
    includedBooks: [
      { title: 'The Path of Perfection', author: 'Srila Prabhupada', pages: 180, value: 100 },
      { title: 'The Perfection of Yoga', author: 'Srila Prabhupada', pages: 120, value: 80 },
      { title: 'Perfect Questions Perfect Answers', author: 'Srila Prabhupada', pages: 140, value: 90 },
      { title: 'Easy Journey to Other Planets', author: 'Srila Prabhupada', pages: 140, value: 100 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Easy Journey: The Anti-Material World',
        pages: [
          {
            pageNumber: 18,
            title: 'Transcending Material Spacetime',
            content: 'Material scientists are endeavoring to reach the moon and Mars with mechanical rockets. But the Vedic literatures explain that beyond the highest material star system lies the spiritual sky, where every word is a song, every step is a dance, and the supreme constant is unending bliss.'
          }
        ]
      }
    ],
    tags: ['Combo', 'Beginner', 'Cosmology', 'Space', 'Bestseller'],
    isBestSeller: true
  },

  // 7. Beginner II Combo (English) - 17221
  {
    id: 'hkm-17221',
    sku: 'BEG2-EN',
    title: 'Beginner II Combo (English)',
    subtitle: 'Chant & Be Happy; Beyond Birth and Death; The Laws of Nature; Matchless Gift; Introduction to Bhagavad-gita',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Beginner',
    language: 'English',
    originalPrice: 380,
    price: 249,
    discountPercent: 34,
    rating: 5.0,
    reviewCount: 390,
    pages: 540,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-07-4',
    coverImage: 'images/book-covers/beginner-ii-combo.png',
    coverColor: '#4f305b',
    spineColor: '#321c3b',
    description: 'Five introductory books covering mantra meditation, the soul beyond birth and death, natural law, the value of spiritual knowledge, and an introduction to Bhagavad-gita. Regular price ₹380; sale price ₹249.',
    whatYouWillLearn: [
      'The Maha-Mantra: Hare Krishna, Hare Krishna, Krishna Krishna, Hare Hare / Hare Rama, Hare Rama, Rama Rama, Hare Hare',
      'The acoustic mechanics of clearing the dust from the mirror of the mind (Ceto-darpana-marjanam)',
      'Why George Harrison embraced Krishna consciousness and recorded the Radha Krishna Temple album',
      'How karma operates as an exact natural law that governs every living entity'
    ],
    includedBooks: [
      { title: 'Chant & Be Happy', author: 'Srila Prabhupada', pages: 120, value: 70 },
      { title: 'Beyond Birth and Death', author: 'Srila Prabhupada', pages: 100, value: 70 },
      { title: 'The Laws of Nature', author: 'Srila Prabhupada', pages: 110, value: 80 },
      { title: 'Matchless Gift', author: 'Srila Prabhupada', pages: 110, value: 80 },
      { title: 'Introduction to Bhagavad-gita', author: 'Srila Prabhupada', pages: 100, value: 80 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Chant and Be Happy: The Sound of Freedom',
        pages: [
          {
            pageNumber: 8,
            title: 'George Harrison on the Maha-Mantra',
            content: 'George Harrison: "When you start chanting the Hare Krishna mantra, it cleanses your perception. You feel this profound peacefulness and joy that comes from deep within your own heart, not from anything you have purchased or achieved in the world."'
          }
        ]
      }
    ],
    tags: ['Combo', 'Beginner', 'Mantra', 'George Harrison', 'Bestseller'],
    isBestSeller: true
  },

  // 8. Beginner I Combo (English) - 17222
  {
    id: 'hkm-17222',
    sku: 'SPEC-EN',
    title: 'Beginner I Combo (English)',
    subtitle: 'Krishna: Reservoir of Pleasure; Transcendental Teachings of Prahlada; Prabhupada: Messenger; Teachings of Chaitanya; Young Devotees',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Combo',
    level: 'Beginner',
    language: 'English',
    originalPrice: 550,
    price: 449,
    discountPercent: 18,
    rating: 4.9,
    reviewCount: 220,
    pages: 760,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-08-1',
    coverImage: 'images/book-covers/special-combo.png',
    coverColor: '#8a2b3b',
    spineColor: '#581924',
    description: 'A special spiritual collection featuring Krishna\'s pastimes, Prahlada Maharaja\'s teachings, the life and mission of Srila Prabhupada, Lord Chaitanya\'s teachings, and devotional stories for young readers. Regular price ₹550; sale price ₹449.',
    whatYouWillLearn: [
      'The steadfast devotion of 5-year-old Prahlada Maharaja against tyrannical persecution',
      'The courageous transatlantic voyage of an elderly spiritual master with forty rupees and a crate of books',
      'How to introduce timeless spiritual values to children and students',
      'The reservoir of all transcendental pleasure through Krishna devotion'
    ],
    includedBooks: [
      { title: 'Krishna: The Reservoir of Pleasure', author: 'Srila Prabhupada', pages: 130, value: 80 },
      { title: 'Transcendental Teachings of Prahlada Maharaja', author: 'Srila Prabhupada', pages: 160, value: 100 },
      { title: 'Prabhupada: Messenger of the Supreme Lord', author: 'Satsvarupa dasa Goswami', pages: 180, value: 120 },
      { title: 'Teachings of Lord Chaitanya', author: 'Srila Prabhupada', pages: 160, value: 120 },
      { title: 'Young Devotees of Lord Krishna', author: 'HKM Publications', pages: 130, value: 130 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Messenger of the Supreme Lord: The Jaladuta Diary',
        pages: [
          {
            pageNumber: 14,
            title: 'Mid-Atlantic Crossing, September 1965',
            content: 'Suffering two massive heart attacks at sea, Srila Prabhupada placed his life fully in Krishna\'s hands. On the 35th day, as the Jaladuta docked in Boston harbor, he wrote: "I do not know why You have brought me here. But I know that if You desire, You can make my words understood."'
          }
        ]
      }
    ],
    tags: ['Combo', 'Beginner', 'Stories', 'Family', 'History'],
    isBestSeller: true
  },

  // 9. Sri Chaitanya-charitamrita Set (English) - 17223
  {
    id: 'hkm-17223',
    sku: 'SET-CC-EN',
    title: 'Sri Chaitanya-charitamrita Set (English)',
    subtitle: 'The Multi-Volume Masterpiece Presenting the Life and Teachings of Sri Chaitanya Mahaprabhu',
    author: 'Srila Krishnadasa Kaviraja Goswami / A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Set',
    level: 'Advanced',
    language: 'English',
    originalPrice: 5500,
    price: 4999,
    discountPercent: 9,
    rating: 5.0,
    reviewCount: 310,
    pages: 4200,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-09-8',
    coverImage: 'images/book-covers/chaitanya-charitamrita-set.jpg',
    coverColor: '#632D35',
    spineColor: '#43181f',
    description: 'The multi-volume Sri Chaitanya-charitamrita set, presenting the life and teachings of Sri Chaitanya Mahaprabhu. Regular price ₹5500; sale price ₹4999.',
    whatYouWillLearn: [
      'Adi-lila: The theological identity of Sri Chaitanya Mahaprabhu as Radha and Krishna combined',
      'Madhya-lila: Mahaprabhu\'s extensive travels through South India, defeating scholastic Mayavada philosophy at Varanasi',
      'Antya-lila: The profound ecstatic moods of separation (Vipralambha) experienced at Jagannath Puri',
      'The Siksastakam: The eight core verses penned directly by Sri Chaitanya Mahaprabhu'
    ],
    includedBooks: [
      { title: 'Adi-lila (Complete Volumes)', author: 'Srila Prabhupada', pages: 1400, value: 1800 },
      { title: 'Madhya-lila (Complete Volumes)', author: 'Srila Prabhupada', pages: 1500, value: 1900 },
      { title: 'Antya-lila (Complete Volumes)', author: 'Srila Prabhupada', pages: 1300, value: 1800 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Adi-lila: The Siksastakam',
        pages: [
          {
            pageNumber: 20,
            title: 'Text 1: Ceto-Darpana-Marjanam',
            content: 'ceto-darpana-marjanam bhava-maha-davagni-nirvapanam / sreyah-kairava-candrika-vitaranam vidya-vadhu-jivanam. Glory to the Sri Krishna Sankirtana, which cleanses the heart of all the dust accumulated for years and extinguishes the fire of conditional life, of repeated birth and death!'
          }
        ]
      }
    ],
    tags: ['Set', 'Advanced', 'Chaitanya', 'Masterpiece', 'Hardcover'],
    isBestSeller: true
  },

  // 10. Srila Prabhupada-lilamrita Set (English) - 17224
  {
    id: 'hkm-17224',
    sku: 'SET-PL-EN',
    title: 'Srila Prabhupada-lilamrita Set (English)',
    subtitle: 'A Multi-Volume Biography Documenting the Life, Journey, Teachings, and Mission of His Divine Grace',
    author: 'Satsvarupa dasa Goswami',
    category: 'Books Set',
    level: 'Beginner',
    language: 'English',
    originalPrice: 14000,
    price: 13299,
    discountPercent: 5,
    rating: 5.0,
    reviewCount: 185,
    pages: 2800,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-10-4',
    coverImage: 'images/book-covers/prabhupada-lilamrita-set.jpg',
    coverColor: '#1a3754',
    spineColor: '#0e2338',
    description: 'A multi-volume biography documenting the life, journey, teachings, and mission of His Divine Grace A. C. Bhaktivedanta Swami Prabhupada. Regular price ₹14000; sale price ₹13299.',
    whatYouWillLearn: [
      'Volume 1: A Lifetime in Preparation (Calcutta, Allahabad, Vrindavan, and Jhansi)',
      'Volume 2: Planting the Seed (New York City, 1965–1966 and the historic Tompkins Square Park chants)',
      'Volume 3: In Every Town and Village (Expanding to San Francisco, London, Germany, and India)',
      'The personal humility, compassion, scholarly rigor, and unwavering devotion of a modern saint'
    ],
    includedBooks: [
      { title: 'Vol 1: A Lifetime in Preparation', author: 'Satsvarupa dasa Goswami', pages: 480, value: 2400 },
      { title: 'Vol 2: Planting the Seed', author: 'Satsvarupa dasa Goswami', pages: 460, value: 2300 },
      { title: 'Vol 3: In Every Town and Village', author: 'Satsvarupa dasa Goswami', pages: 510, value: 2500 },
      { title: 'Vol 4-6: Global Renaissance', author: 'Satsvarupa dasa Goswami', pages: 1350, value: 6800 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Volume 2: The Bowery Days',
        pages: [
          {
            pageNumber: 34,
            title: 'A Solitary Pioneer in Manhattan',
            content: 'Living in a small, unheated room on the Bowery, cooking alone and typing manuscripts on his portable Remington, Srila Prabhupada never felt alone. "I am never alone," he told an early visitor. "My spiritual master and Krishna are always with me."'
          }
        ]
      }
    ],
    tags: ['Set', 'Biography', 'Srila Prabhupada', 'Heritage'],
    isNewArrival: true
  },

  // 11. Srimad Bhagavatam Set (English) - 17225
  {
    id: 'hkm-17225',
    sku: 'SET-SB-EN',
    title: 'Srimad Bhagavatam Set (English)',
    subtitle: 'A Multi-Volume Edition Presenting Classical Vedic Teachings, Devotional Narratives, and Glories of Supreme Lord',
    author: 'Srila Vyasadeva / A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Books Set',
    level: 'Advanced',
    language: 'English',
    originalPrice: 10000,
    price: 8800,
    discountPercent: 12,
    rating: 5.0,
    reviewCount: 480,
    pages: 8600,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-11-1',
    coverImage: 'images/book-covers/srimad-bhagavatam-set.png',
    coverColor: '#7a2228',
    spineColor: '#4f1418',
    description: 'A multi-volume edition of Srimad Bhagavatam, presenting classical Vedic teachings, devotional narratives, and the glories of the Supreme Lord. Regular price ₹10000; sale price ₹8800.',
    whatYouWillLearn: [
      'The 10 primary subject matters of the Puranas: Sarga, Visarga, Sthana, Posana, Uti, Manvantara, Isa-anukatha, Nirodha, Mukti, and Asraya',
      'The cosmic creation, deluge, planetary structures, and time calculations from atom to millennium',
      'The historical biographies of Dhruva, Prahlada, Ambarisha, Bharata Maharaja, and Prithu',
      'The Tenth Canto: The complete pastimes of Lord Sri Krishna in Vrindavan, Mathura, and Dvaraka'
    ],
    includedBooks: [
      { title: 'Cantos 1 to 4: Creation & Primary Sovereignty', author: 'Srila Prabhupada', pages: 2800, value: 3400 },
      { title: 'Cantos 5 to 9: Universal Geography & Imperial Dynasties', author: 'Srila Prabhupada', pages: 3100, value: 3600 },
      { title: 'Cantos 10 to 12: Summum Bonum & Kali-yuga Prophecies', author: 'Srila Prabhupada', pages: 2700, value: 3000 }
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Canto 1, Chapter 1: Questions by the Sages',
        pages: [
          {
            pageNumber: 1,
            title: 'Text 1: Om Namo Bhagavate Vasudevaya',
            content: 'janmady asya yato \'nvayad itaratas carthesv abhijnah svarat / tene brahma hrda ya adi-kavaye muhyanti yat surayah... O my Lord, Sri Krishna, son of Vasudeva, O all-pervading Personality of Godhead, I offer my respectful obeisances unto You. I meditate upon Lord Sri Krishna because He is the Absolute Truth and the primeval cause of all causes.'
          }
        ]
      }
    ],
    tags: ['Set', 'Srimad Bhagavatam', 'Vedas', 'Masterpiece', 'Hardcover'],
    isBestSeller: true
  },

  // 12. Single Book - Bhagavad Gita - As It Is (English)
  {
    id: 'hkm-bg-en',
    sku: 'BG-EN',
    title: 'Bhagavad Gita As-It-Is (English)',
    subtitle: 'Bhagavad Gita As-It-Is (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 500,
    price: 399,
    discountPercent: 20,
    rating: 5.0,
    reviewCount: 650,
    pages: 924,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-12-8',
    coverImage: 'images/book-covers/bg-english.jpg',
    coverColor: '#b85d19',
    spineColor: '#803c0b',
    description: 'The largest-selling and most widely read edition of the Bhagavad-gita in the world. Srila Prabhupada presents Krishna\'s divine dialogue with clarity, intellectual rigor, and direct devotional realization.',
    whatYouWillLearn: [
      'The nature of consciousness, karma, material nature, time, and the supreme controller',
      'The immortality of the soul and the process of spiritual transmigration',
      'How to live without anxiety through Nishkama Karma Yoga and Bhakti Yoga',
      'The vision of the Universal Form (Vishwarupa) and transcendental knowledge'
    ],
    sampleChapters: [
      {
        chapterNumber: 2,
        title: 'Bhagavad Gita As-It-Is (English)',
        pages: [
          {
            pageNumber: 88,
            title: 'Bhagavad Gita As-It-Is (English)',
            content: 'dehino \'smin yatha dehe kaumaram yauvanam jara / tatha dehantara-praptir dhiras tatra na muhyati: As the embodied soul continuously passes, in this body, from boyhood to youth to old age, the soul similarly passes into another body at death. A sober person is not bewildered by such a change.'
          }
        ]
      }
    ],
    tags: ['Bhagavad Gita', 'Single Book', 'Bestseller', 'English'],
    isBestSeller: true
  },

  // 13. Single Book - Bhagavad Gita As It Is (Assamese)
  {
    id: 'hkm-bg-as',
    sku: 'BG-AS',
    title: 'Bhagavad Gita – As It Is (Assamese)',
    subtitle: 'Bhagavad Gita – As It Is (Assamese)',
    author: 'কৃষ্ণকৃপাশ্ৰীমূৰ্তি এ. চি. ভক্তিবেদান্ত স্বামী প্ৰভুপাদ',
    category: 'Single Book',
    level: 'Beginner',
    language: 'Assamese',
    originalPrice: 400,
    price: 349,
    discountPercent: 13,
    rating: 5.0,
    reviewCount: 420,
    pages: 720,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-13-5',
    coverImage: 'images/book-covers/bg-assamese.jpg',
    coverColor: '#B56A35',
    spineColor: '#8a481d',
    description: 'ভগৱান শ্ৰীকৃষ্ণৰ অমৰ বাণী। কুৰুক্ষেত্ৰৰ যুদ্ধক্ষেত্ৰত অৰ্জুনক প্ৰদান কৰা ভগৱদ্গীতাৰ মূল সংস্কৃত শ্লোক, অসমীয়া পদ্যানুবাদ আৰু শ্ৰীল প্ৰভুপাদৰ প্ৰামাণিক তাৎপৰ্য্যৰে সমৃদ্ধ অসমীয়া সংস্কৰণ।',
    whatYouWillLearn: [
      'আত্মা আৰু শৰীৰৰ পাৰ্থক্য: আত্মা অবিনাশী, নিত্য আৰু শাশ্বত',
      'কৰ্মযোগ, জ্ঞানযোগ আৰু ভক্তিযোগৰ সাৰসংগ্ৰহ',
      'প্ৰকৃতিৰ তিনি গুণ: সত্ত্ব, ৰজ আৰু তম গুণৰ পৰা মুক্তিৰ উপায়',
      'সৰ্বধৰ্মান পৰিত্যজ্য: শ্ৰীকৃষ্ণৰ চৰণত সৰ্বতোভাৱে আত্মনিবেদনৰ পৰম পথ'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Bhagavad Gita – As It Is (Assamese)',
        pages: [
          {
            pageNumber: 22,
            title: 'Bhagavad Gita – As It Is (Assamese)',
            content: 'বাসাংসি জীৰ্ণানি যথা বিহায় নবানি গৃহ্ণাতি নৰোঽপৰাণি । তথা শৰীৰাণি বিহায় জীৰ্ণা ন্যন্যানি সংযাতি নবানি দেহী ॥'
          }
        ]
      }
    ],
    tags: ['Assamese', 'Bhagavad Gita', 'Prabhupada', 'Bestseller'],
    isBestSeller: true
  },

  // 14. Single Book - Bhagavad Gita As It Is (Bengali)
  {
    id: 'hkm-bg-bn',
    sku: 'BG-BN',
    title: 'Bhagavad Gita – As It Is (Bengali)',
    subtitle: 'Bhagavad Gita – As It Is (Bengali)',
    author: 'এ. সি. ভক্তিবেদান্ত স্বামী প্রভুপাদ',
    category: 'Single Book',
    level: 'Beginner',
    language: 'Bengali',
    originalPrice: 400,
    price: 349,
    discountPercent: 13,
    rating: 4.9,
    reviewCount: 395,
    pages: 740,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-14-2',
    coverImage: 'images/book-covers/bg-bengali.jpg',
    coverColor: '#4a253b',
    spineColor: '#321626',
    description: 'শ্রীমদ্ভগবদ্গীতা যথাযথ বাংলা ভাষায় প্রকাশিত সর্বশ্রেষ্ঠ প্রামাণিক সংস্করণ। বিশ্ববিখ্যাত শ্রীল প্রভুপাদের গভীর ভক্তিভাবাপন্ন অনুধ্যান ও তাৎপর্য সহ রচিত।',
    whatYouWillLearn: [
      'আত্মা, পরমাত্মা ও জড় জগতের ত্রিতাপ জ্বালা মুক্তির প্রত্যক্ষ দিকনির্দেশনা',
      'যোগতত্ত্বের পূর্ণতা: পরমেশ্বর শ্রীকৃষ্ণের চরণে ভক্তিযোগের মহিমা',
      'কর্মফল থেকে মুক্তির উপায় এবং নিষ্কাম কর্মের শক্তি'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Bhagavad Gita – As It Is (Bengali)',
        pages: [
          {
            pageNumber: 34,
            title: 'Bhagavad Gita – As It Is (Bengali)',
            content: 'পত্রং পুষ্পং ফলং তোয়ং যো মে ভক্ত্যা প্রযচ্ছতি । তদহং ভক্ত্যুপহৃতমশ্নামি প্রযতাত্মনঃ ॥'
          }
        ]
      }
    ],
    tags: ['Bengali', 'Bhagavad Gita', 'Prabhupada', 'Bestseller'],
    isBestSeller: true
  },

  // 15. Single Book - Bhagavad Gita As It Is (Hindi)
  {
    id: 'hkm-bg-hi',
    sku: 'BG-HI',
    title: 'Bhagavad Gita – As It Is (Hindi)',
    subtitle: 'Bhagavad Gita – As It Is (Hindi)',
    author: 'ए. सी. भक्तिवेदांत स्वामी प्रभुपाद',
    category: 'Single Book',
    level: 'Beginner',
    language: 'Hindi',
    originalPrice: 400,
    price: 349,
    discountPercent: 13,
    rating: 5.0,
    reviewCount: 520,
    pages: 750,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-15-9',
    coverImage: 'images/book-covers/bg-hindi.jpg',
    coverColor: '#9c3826',
    spineColor: '#632115',
    description: 'श्रीमद्भगवद्गीता यथारूप विश्व भर में सर्वाधिक पढ़ी जाने वाली प्रामाणिक गीता है। बिना किसी मनमाने अर्थ या मिलावट के, भगवान श्रीकृष्ण के उपदेशों को ठीक उसी रूप में प्रस्तुत किया गया है।',
    whatYouWillLearn: [
      'आत्मा का शाश्वत स्वरूप एवं देहांतरण का वैज्ञानिक सिद्धांत',
      'कर्म, अकर्म और विकर्म का रहस्य: बंधनों से सर्वथा मुक्ति',
      'शरणागति का परम मार्ग: मनमना भव मद्भक्तो मद्याजी मां नमस्कुरु'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Bhagavad Gita – As It Is (Hindi)',
        pages: [
          {
            pageNumber: 66,
            title: 'Bhagavad Gita – As It Is (Hindi)',
            content: 'सर्वधर्मान्परित्यज्य मामेकं शरणं व्रज । अहं त्वां सर्वपापेभ्यो मोक्षयिष्यामि मा शुचः ॥'
          }
        ]
      }
    ],
    tags: ['Hindi', 'Bhagavad Gita', 'Prabhupada', 'Bestseller'],
    isBestSeller: true
  },

  // 16. Single Book - The Science of Self-Realization (English)
  {
    id: 'hkm-ssr-en',
    sku: 'SSR-EN',
    title: 'The Science of Self-Realization (English)',
    subtitle: 'The Science of Self-Realization (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Advanced',
    language: 'English',
    originalPrice: 280,
    price: 199,
    discountPercent: 29,
    rating: 4.9,
    reviewCount: 280,
    pages: 360,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-16-6',
    coverImage: 'images/book-covers/science-of-self-realization.jpg',
    coverColor: '#c45118',
    spineColor: '#8a330b',
    description: 'Within this book, Srila Prabhupada discusses yoga in the modern age, meditation, karma, reincarnation, the superconscious state, and the solutions to global social and political problems through spiritual enlightenment.',
    whatYouWillLearn: [
      'The scientific definition of the self distinct from biological matter',
      'Interviews with scholars, journalists, and religious leaders exploring consciousness',
      'The path of inner purification through mantra meditation'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'The Science of Self-Realization (English)',
        pages: [
          {
            pageNumber: 12,
            title: 'The Science of Self-Realization (English)',
            content: 'Realization of the self begins with understanding that you are not this physical body. The body changes, but the conscious observer remains constant throughout lifetime after lifetime.'
          }
        ]
      }
    ],
    tags: ['Self-Realization', 'Philosophy', 'Science of Soul', 'English'],
    isBestSeller: true
  },

  // 17. Single Book - Coming Back: The Science of Reincarnation (English)
  {
    id: 'hkm-cb-en',
    sku: 'CB-EN',
    title: 'Coming Back (English)',
    subtitle: 'Coming Back (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.8,
    reviewCount: 195,
    pages: 160,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-17-3',
    coverImage: 'images/book-covers/coming-back.jpg',
    coverColor: '#2b5f88',
    spineColor: '#193f5d',
    description: 'What happens when we die? Drawing on the timeless knowledge of Vedic literatures and contemporary research, Coming Back explains the precise laws governing the journey of the soul after the demise of the physical body.',
    whatYouWillLearn: [
      'How the subtle mental body carries the soul from one form to another',
      'Karma: the law of action and reaction shaping future destinies',
      'How to break free from the perpetual cycle of birth and death'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Coming Back (English)',
        pages: [
          {
            pageNumber: 5,
            title: 'Coming Back (English)',
            content: 'Death is simply the shedding of worn-out clothes. The soul never ceases to exist, continuing its journey toward higher or lower consciousness according to desire.'
          }
        ]
      }
    ],
    tags: ['Reincarnation', 'Soul', 'Karma', 'English']
  },

  
  // Single Book - Beyond Illusion And Doubt (English)
  {
    id: 'hkm-bid-en',
    sku: 'BID-EN',
    title: 'Beyond Illusion And Doubt (English)',
    subtitle: 'A Revolutionary Vedic Critique of Western Philosophical Traditions',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Advanced',
    language: 'English',
    originalPrice: 199,
    price: 149,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 210,
    pages: 288,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-31-9',
    coverImage: 'images/book-covers/Beyond-Illusion-and-Doubt.jpg',
    coverColor: '#122538',
    spineColor: '#0c1824',
    description: 'Srila Prabhupada examines the ideas of fourteen major Western philosophers, from Socrates to Jean-Paul Sartre, through the lens of timeless Vedic wisdom.',
    whatYouWillLearn: [
      'A Vedic critique of Western philosophical traditions from Socrates to Sartre',
      'The resolution of existential doubt through direct perception of transcendental truth',
      'The synthesis of intellect, reason, and pure devotional service'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Beyond Illusion and Doubt',
        pages: [
          {
            pageNumber: 1,
            title: 'Socrates and the Immortality of the Soul',
            content: 'Socrates was right in asserting that the soul is immortal. But beyond knowing that the soul lives forever, one must know what the soul does in eternity.'
          }
        ]
      }
    ],
    tags: ['Philosophy', 'Western Thought', 'Vedas', 'English', 'Bestseller'],
    isBestSeller: true
  },

  // Single Book - Chant & Be Happy (English)
  {
    id: 'hkm-cbh-en',
    sku: 'CBH-EN',
    title: 'Chant & Be Happy (English)',
    subtitle: 'The Power of Mantra Meditation with George Harrison and John Lennon',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 5.0,
    reviewCount: 315,
    pages: 120,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-32-6',
    coverImage: 'images/book-covers/chant-and-be-happy.jpg',
    coverColor: '#c98a2c',
    spineColor: '#8a5c18',
    description: 'Featuring historic interviews with George Harrison and John Lennon on the power of mantra meditation, and Srila Prabhupada\'s explanations of the science of chanting Hare Krishna.',
    whatYouWillLearn: [
      'The inner spiritual science of sound vibration and transcendental frequency',
      'Historic conversations with George Harrison and John Lennon on inner peace',
      'How chanting cleanses the dust from the mirror of the mind'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'The Sound of Freedom',
        pages: [
          {
            pageNumber: 8,
            title: 'George Harrison on the Maha-Mantra',
            content: 'Everyone is looking for Krishna. Some don\'t realize that they are, but they are. Chanting Hare Krishna gives you a feeling of real peace and security.'
          }
        ]
      }
    ],
    tags: ['Mantra', 'Meditation', 'George Harrison', 'English', 'Bestseller'],
    isBestSeller: true
  },

  // 18. Single Book - Raja-Vidya: The King of Knowledge (English)
  {
    id: 'hkm-rv-en',
    sku: 'RV-EN',
    title: 'Raja Vidya (English)',
    subtitle: 'Raja Vidya (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 160,
    pages: 140,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-18-0',
    coverImage: 'images/book-covers/Raja-Vidya.png',
    coverColor: '#bfa026',
    spineColor: '#806914',
    description: 'Lord Krishna declares the knowledge of devotional service to be the king of education, the most secret of secrets, the purest knowledge, giving direct perception of the self by realization.',
    whatYouWillLearn: [
      'The difference between mundane academic learning and spiritual realization',
      'The royal secret: how devotional service yields immediate inner joy',
      'How anyone, regardless of background, can attain the highest perfection'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Raja Vidya (English)',
        pages: [
          {
            pageNumber: 1,
            title: 'Raja Vidya (English)',
            content: 'This knowledge is directly perceivable. You don\'t have to wait for the afterlife to experience spiritual peace; it transforms your life immediately.'
          }
        ]
      }
    ],
    tags: ['Raja Vidya', 'Knowledge', 'Gita', 'English']
  },

  // 19. Single Book - Elevation to Krishna Consciousness (English)
  {
    id: 'hkm-ekc-en',
    sku: 'EKC-EN',
    title: 'Elevation to Krishna Consciousness (English)',
    subtitle: 'Elevation to Krishna Consciousness (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.8,
    reviewCount: 140,
    pages: 120,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-19-7',
    coverImage: 'images/book-covers/Elevation-to-krisna-English.jpg',
    coverColor: '#d97d25',
    spineColor: '#965212',
    description: 'A deeply motivating guide to lifting oneself above the anxieties of day-to-day material life into the sublime atmosphere of transcendental peace and pure God consciousness.',
    whatYouWillLearn: [
      'The symptoms of an awakened soul versus a conditioned soul',
      'Methods for calming the restless mind in modern urban environments',
      'The joy of offering daily actions and meals in devotional service'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Elevation to Krishna Consciousness (English)',
        pages: [
          {
            pageNumber: 8,
            title: 'Elevation to Krishna Consciousness (English)',
            content: 'Everyone is seeking peace, but searching in the wrong direction. Only when we reconnect with the source of all tranquility does the mind settle into silence.'
          }
        ]
      }
    ],
    tags: ['Consciousness', 'Meditation', 'Peace', 'English']
  },

  // 20. Single Book - Beyond Birth and Death (English)
  {
    id: 'hkm-bbd-en',
    sku: 'BBD-EN',
    title: 'Beyond Birth And Death (English)',
    subtitle: 'Beyond Birth And Death (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 310,
    pages: 96,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-20-3',
    coverImage: 'images/book-covers/beyond-birth-and-death.jpg',
    coverColor: '#e0d8c8',
    spineColor: '#6a6254',
    description: 'One of the most famous small books by Srila Prabhupada. In just six concise chapters, it unlocks the eighth chapter of Bhagavad Gita, unveiling the secret to transcending mortality.',
    whatYouWillLearn: [
      'The scientific reality of the soul\'s immortality',
      'The art of dying: how consciousness at the final moment determines the next life',
      'Anta-kale ca mam eva smaran: remembering Krishna at the time of departure'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Beyond Birth And Death (English)',
        pages: [
          {
            pageNumber: 3,
            title: 'Beyond Birth And Death (English)',
            content: 'The body is a vehicle, like a motorcar. The driver is within. When the machine wears out, the driver steps out unharmed.'
          }
        ]
      }
    ],
    tags: ['Immortality', 'Bestseller', 'Beginner', 'English'],
    isBestSeller: true
  },

  // 21. Single Book - Perfect Questions, Perfect Answers (English)
  {
    id: 'hkm-pqpa-en',
    sku: 'PQPA-EN',
    title: 'Perfect Questions Perfect Answers (English)',
    subtitle: 'Perfect Questions Perfect Answers (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 220,
    pages: 110,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-21-0',
    coverImage: 'images/book-covers/PQPA-English_Front.jpg',
    coverColor: '#2b5138',
    spineColor: '#183321',
    description: 'The real-life conversations in Mayapur, West Bengal, between Bob Cohen, an inquiring American Peace Corps worker, and Srila Prabhupada. Honest questions about life, God, work, and morality answered with clarity.',
    whatYouWillLearn: [
      'Practical spirituality for students and working professionals',
      'How to know what God wants from our individual lives',
      'Vegetarianism, karma, and spiritual discipline simplified'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Perfect Questions Perfect Answers (English)',
        pages: [
          {
            pageNumber: 10,
            title: 'Perfect Questions Perfect Answers (English)',
            content: 'Work done for one\'s own selfish gratification produces karma. But work performed as an offering to God liberates the worker from all bondages.'
          }
        ]
      }
    ],
    tags: ['Dialogue', 'Peace Corps', 'Practical Wisdom', 'English']
  },

  // 22. Single Book - The Matchless Gift (English)
  {
    id: 'hkm-mg-en',
    sku: 'MG-EN',
    title: 'Matchless Gift (English)',
    subtitle: 'Matchless Gift (English)',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 275,
    pages: 140,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-22-7',
    coverImage: 'images/book-covers/The-Matchless-Gift.png',
    coverColor: '#D5A84C',
    spineColor: '#96742a',
    description: 'The Matchless Gift traces the historic beginnings of the Hare Krishna movement on New York\'s Lower East Side and presents the timeless gift of Krishna consciousness to the modern world.',
    whatYouWillLearn: [
      'The highest gift a human being can give or receive: transcendental knowledge',
      'How spiritual love transforms conflict into universal brotherhood',
      'The power of chanting the Hare Krishna Maha-Mantra'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Matchless Gift (English)',
        pages: [
          {
            pageNumber: 1,
            title: 'Matchless Gift (English)',
            content: 'Material gifts perish with time. But the gift of spiritual knowledge and devotional service remains with the soul eternally.'
          }
        ]
      }
    ],
    tags: ['Matchless Gift', 'Heritage', 'History', 'English'],
    isBestSeller: true
  },

  // 23. Single Book - अतुलनीय उपहार (The Matchless Gift - Hindi)
  {
    id: 'hkm-mg-hi',
    sku: 'MG-HI',
    title: 'Matchless Gift (Hindi)',
    subtitle: 'Matchless Gift (Hindi)',
    author: 'ए. सी. भक्तिवेदांत स्वामी प्रभुपाद',
    category: 'Single Book',
    level: 'Beginner',
    language: 'Hindi',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.9,
    reviewCount: 180,
    pages: 135,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-23-4',
    coverImage: 'images/book-covers/matchless-gift-hindi.webp',
    coverColor: '#d69e3a',
    spineColor: '#8a621e',
    description: 'अतुलनीय उपहार पुस्तक में श्रील प्रभुपाद ने न्यूयॉर्क के 26 सेकंड एवेन्यू से प्रारंभ हुए विश्वव्यापी कृष्णभावनामृत आंदोलन के आरंभिक दिनों और इस परम उपहार के प्रभाव का सजीव वर्णन किया है।',
    whatYouWillLearn: [
      'आधुनिक समाज के लिए भगवत्प्रेम का अनुपम उपहार',
      'मंत्र ध्यान और आत्मिक शांति का सरल व्यावहारिक मार्ग'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Matchless Gift (Hindi)',
        pages: [
          {
            pageNumber: 5,
            title: 'Matchless Gift (Hindi)',
            content: 'इस संसार में वास्तविक उपहार वही है जो जीव को जन्म-मृत्यु के चक्र से छुड़ाकर भगवान के शाश्वत धाम में ले जाए।'
          }
        ]
      }
    ],
    tags: ['Hindi', 'Matchless Gift', 'Prabhupada']
  },

  // 24. Single Book - অতুলনীয় উপহাৰ (The Matchless Gift - Bengali)
  {
    id: 'hkm-mg-bn',
    sku: 'MG-BN',
    title: 'Matchless Gift (Bengali)',
    subtitle: 'Matchless Gift (Bengali)',
    author: 'এ. সি. ভক্তিবেদান্ত স্বামী প্রভুপাদ',
    category: 'Single Book',
    level: 'Beginner',
    language: 'Bengali',
    originalPrice: 80,
    price: 60,
    discountPercent: 25,
    rating: 4.8,
    reviewCount: 165,
    pages: 135,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-24-1',
    coverImage: 'images/book-covers/The-Matchless-Gift.png',
    coverColor: '#d69e3a',
    spineColor: '#8a621e',
    description: 'শ্রীল প্রভুপাদের এই যুগান্তকারী গ্রন্থটি আধুনিক মানুষকে পরমেশ্বর শ্রীকৃষ্ণের সাথে শাশ্বত সম্পর্ক পুনরুজ্জীবিত করার পথ দেখায়।',
    whatYouWillLearn: [
      'ভগবান শ্রীকৃষ্ণের প্রতি শুদ্ধ ভক্তির রূপরেখা',
      'মহামন্ত্র হরেনাম জপের অপ্রাকৃত শক্তি'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Matchless Gift (Bengali)',
        pages: [
          {
            pageNumber: 4,
            title: 'Matchless Gift (Bengali)',
            content: 'সংসারের অনিত্য প্রাপ্তির মাঝে আত্মোপলব্ধির সম্পদই হলো মানুষের জীবনের একমাত্র সার।'
          }
        ]
      }
    ],
    tags: ['Bengali', 'Matchless Gift', 'Prabhupada']
  },

  // 25. Single Book - Krishna: The Reservoir of Pleasure (English)
  {
    id: 'hkm-krp-en',
    sku: 'KRP-EN',
    title: 'Krishna: The Reservoir of Pleasure',
    subtitle: 'And Other Essays on Vedic Science and Transcendental Bliss',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 95,
    price: 75,
    discountPercent: 21,
    rating: 4.9,
    reviewCount: 175,
    pages: 130,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-25-8',
    coverImage: 'images/book-covers/krishna-reservoir-of-pleasure.jpg',
    coverColor: '#3a7251',
    spineColor: '#244e35',
    description: 'Every living entity is seeking pleasure. But material pleasure is limited and flickers away. This profound work explains how connecting with Krishna, the reservoir of all pleasure, provides inexhaustible spiritual joy.',
    whatYouWillLearn: [
      'The difference between temporal sensory gratification and eternal spiritual bliss',
      'The divine identity of Lord Krishna in the Vedic canon'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'The Reservoir of Pleasure',
        pages: [
          {
            pageNumber: 3,
            title: 'Finding the Ocean of Joy',
            content: 'A drop of water in the desert cannot quench thirst. We need the limitless ocean of nectar that flows from loving service to Krishna.'
          }
        ]
      }
    ],
    tags: ['Pleasure', 'Krishna', 'Bliss', 'English']
  },

  // 26. Single Book - The Hare Krishna Challenge (English)
  {
    id: 'hkm-hkc-en',
    sku: 'HKC-EN',
    title: 'The Hare Krishna Challenge',
    subtitle: 'Refuting Materialistic Theories with Uncompromising Vedic Logic',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Beginner',
    language: 'English',
    originalPrice: 90,
    price: 70,
    discountPercent: 22,
    rating: 4.8,
    reviewCount: 150,
    pages: 120,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-26-5',
    coverImage: 'images/book-covers/hare-krishna-challenge.jpg',
    coverColor: '#5a2233',
    spineColor: '#3b1220',
    description: 'A bold, uncompromising intellectual exposition refuting chance-origin theories, atheistic Darwinism, and modern speculative philosophies through Vedic epistemology.',
    whatYouWillLearn: [
      'Scientific flaws in chemical evolution and chance cosmology',
      'The authority of Shabda-pramana (revealed Vedic sound)'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Life from Life',
        pages: [
          {
            pageNumber: 6,
            title: 'Where Does Consciousness Originate?',
            content: 'Matter never produces life. Life produces matter. Inanimate stones never give birth to living children; consciousness is fundamentally irreducible to chemistry.'
          }
        ]
      }
    ],
    tags: ['Philosophy', 'Science', 'Logic', 'English']
  },

  // 27. Single Book - KRSNA: The Supreme Personality of Godhead (English)
  {
    id: 'hkm-krsna-en',
    sku: 'KRSNA-EN',
    title: 'Krsna: The Supreme Personality of Godhead (English)',
    subtitle: 'The Complete Stories of Krishna\'s Transcendental Pastimes with Foreword by George Harrison',
    author: 'A. C. Bhaktivedanta Swami Prabhupada',
    category: 'Single Book',
    level: 'Advanced',
    language: 'English',
    originalPrice: 600,
    price: 449,
    discountPercent: 25,
    rating: 5.0,
    reviewCount: 460,
    pages: 740,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-27-2',
    coverImage: 'images/book-covers/krsna-book-en.jpg',
    coverColor: '#2b5138',
    spineColor: '#1a3323',
    description: 'Srila Prabhupada\'s summary study of the Tenth Canto of Srimad-Bhagavatam. Features enchanting pastimes of Krishna\'s advent in Mathura, childhood in Vrindavan, lifting Govardhana Hill, and reign in Dvaraka.',
    whatYouWillLearn: [
      'The transcendental pastimes of Lord Krishna in Gokula, Vrindavan, and Dvaraka',
      'The philosophical meaning behind the Rasa dance and Krishna\'s sports with the cowherd boys',
      'How hearing Krishna-katha cleanses all misgivings from the heart'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Krsna: The Supreme Personality of Godhead (English)',
        pages: [
          {
            pageNumber: 12,
            title: 'Krsna: The Supreme Personality of Godhead (English)',
            content: 'Like the full moon rising on the eastern horizon, the Supreme Personality of Godhead appeared in the dense darkness of midnight to fulfill the prayers of Devaki and Vasudeva.'
          }
        ]
      }
    ],
    tags: ['Krishna Book', 'George Harrison', 'Stories', 'English', 'Bestseller'],
    isBestSeller: true
  },

  // 28. Single Book - श्रीकृष्ण (KRSNA - Hindi)
  {
    id: 'hkm-krsna-hi',
    sku: 'KRSNA-HI',
    title: 'Krishna: The Supreme Personality of Godhead (Hindi)',
    subtitle: 'Krishna: The Supreme Personality of Godhead (Hindi)',
    author: 'ए. सी. भक्तिवेदांत स्वामी प्रभुपाद',
    category: 'Single Book',
    level: 'Advanced',
    language: 'Hindi',
    originalPrice: 480,
    price: 399,
    discountPercent: 17,
    rating: 5.0,
    reviewCount: 380,
    pages: 680,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-28-9',
    coverImage: 'images/book-covers/krishna-book-hi.jpg',
    coverColor: '#254b32',
    spineColor: '#173121',
    description: 'भगवान श्रीकृष्ण की अलौकिक बाल-लीलाएं, पूतना-वध, दामोदर-लीला, गोवर्धन-धारण एवं द्वारका की लीलाओं का सरल और अत्यंत मधुर हिंदी अनुवाद।',
    whatYouWillLearn: [
      'श्रीकृष्ण की वृंदावन और द्वारका लीलाओं का प्रामाणिक दर्शन',
      'भगवान के प्रति विशुद्ध वात्सल्य और सख्य भाव का अनुभव'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'Krishna: The Supreme Personality of Godhead (Hindi)',
        pages: [
          {
            pageNumber: 14,
            title: 'Krishna: The Supreme Personality of Godhead (Hindi)',
            content: 'कंस के कारागार में चतुर्भुज रूप में शंख, चक्र, गदा और पद्म धारण कर भगवान श्रीकृष्ण ने देवकी और वसुदेव को दर्शन प्रदान किया।'
          }
        ]
      }
    ],
    tags: ['Hindi', 'Krishna Book', 'Prabhupada', 'Bestseller'],
    isBestSeller: true
  },

  // 29. Single Book - শ্রীকৃষ্ণ (KRSNA - Assamese)
  {
    id: 'hkm-krsna-as',
    sku: 'KRSNA-AS',
    title: 'শ্ৰীকৃষ্ণ: পৰম পুৰুষোত্তম ভগৱান (KRSNA - Assamese)',
    subtitle: 'শ্ৰীমদ্ভাগৱতৰ দশম স্কন্ধৰ ভক্তিবেদান্ত তাৎপৰ্য্যপূৰ্ণ অনুবাদ',
    author: 'কৃষ্ণকৃপাশ্ৰীমূৰ্তি এ. চি. ভক্তিবেদান্ত স্বামী প্ৰভুপাদ',
    category: 'Single Book',
    level: 'Advanced',
    language: 'Assamese',
    originalPrice: 320,
    price: 275,
    discountPercent: 14,
    rating: 4.9,
    reviewCount: 290,
    pages: 680,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-29-6',
    coverImage: 'images/book-covers/krishna-book-as.jpg',
    coverColor: '#284f36',
    spineColor: '#183422',
    description: 'ভগৱান শ্ৰীকৃষ্ণৰ দিব্যলীলাৰ অপূৰ্ব বিৱৰণ। গোবৰ্ধন ধাৰণৰ পৰা আৰম্ভ কৰি কংস বধ আৰু দ্বাৰকাৰ ৰাজ্য শাসনলৈকে প্ৰতিটো ঘটনাৰ মনোমোহা বৰ্ণনা।',
    whatYouWillLearn: [
      'শ্ৰীকৃষ্ণৰ বৃন্দাবনৰ বাল্যলীলা আৰু গোপবালকসকলৰ প্ৰেমভাব',
      'অসমৰ আধ্যাত্মিক পৰম্পৰাত কৃষ্ণভক্তিৰ পৰম সৌন্দৰ্য্য'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'শ্ৰীকৃষ্ণৰ জন্ম আৰু বসুদেৱৰ স্তুতি',
        pages: [
          {
            pageNumber: 10,
            title: 'মধ্যৰাত্ৰিৰ অলৌকিক আলোক',
            content: 'ভাদ্ৰ মাহৰ ৰোহিণী নক্ষত্ৰত কংসৰ কাৰাগাৰত কোটি সূৰ্য্যৰ তেজ লৈ স্বয়ং পৰমব্ৰহ্ম শ্ৰীকৃষ্ণ আবিৰ্ভূত হ\'ল।'
          }
        ]
      }
    ],
    tags: ['Assamese', 'Krishna Book', 'Prabhupada']
  },

  // 30. Single Book - শ্রীকৃষ্ণ (KRSNA - Bengali)
  {
    id: 'hkm-krsna-bn',
    sku: 'KRSNA-BN',
    title: 'শ্রীকৃষ্ণ: পরম পুরুষোত্তম ভগবান (KRSNA - Bengali)',
    subtitle: 'শ্রীমদ্ভাগবতের দশম স্কন্ধের ভক্তিবেদান্ত তাৎপর্যমণ্ডিত পাঠ',
    author: 'এ. সি. ভক্তিবেদান্ত স্বামী প্রভুপাদ',
    category: 'Single Book',
    level: 'Advanced',
    language: 'Bengali',
    originalPrice: 320,
    price: 275,
    discountPercent: 14,
    rating: 5.0,
    reviewCount: 340,
    pages: 680,
    publisher: 'The Bhaktivedanta Book Trust',
    publishedYear: 2024,
    isbn: '978-93-84564-30-2',
    coverImage: 'images/book-covers/krishna-book-bn.jpg',
    coverColor: '#2b5138',
    spineColor: '#1a3323',
    description: 'শ্রীকৃষ্ণ কথামৃত সমগ্র বিশ্বের মানুষের হৃদয় আনন্দধারায় অভিষিক্ত করে। শ্রীল প্রভুপাদের অনন্য ভক্তিময় লেখনীতে রচিত পরম প্রামাণিক গ্রন্থ।',
    whatYouWillLearn: [
      'ভগবান শ্রীকৃষ্ণের ব্রজলীলা ও রাসলীলার অপ্রাকৃত গুহ্যতত্ত্ব',
      'প্রেমভক্তির সর্বোচ্চ শিখরে আরোহণের পথপ্রদর্শন'
    ],
    sampleChapters: [
      {
        chapterNumber: 1,
        title: 'শ্রীকৃষ্ণের আবির্ভাব',
        pages: [
          {
            pageNumber: 11,
            title: 'মথুরার কারাগারে শ্রীভগবানের দর্শন',
            content: 'সমস্ত ভক্তদের উদ্ধার এবং অসুরদের বিনাশ করতে পরমেশ্বর শ্রীকৃষ্ণ ধরাতলে অবতীর্ণ হলেন।'
          }
        ]
      }
    ],
    tags: ['Bengali', 'Krishna Book', 'Prabhupada']
  }
];

var CATEGORIES = ['All Books', 'Books Set', 'Books Combo', 'Single Book'];
const LEVELS = ['All Levels', 'Beginner', 'Advanced'];
var LANGUAGES = ['All Languages', 'English', 'Hindi', 'Assamese', 'Bengali'];

const SORT_OPTIONS = [
  { label: 'Popularity', value: 'popular' },
  { label: 'Price: Low to High', value: 'price-asc' },
  { label: 'Price: High to Low', value: 'price-desc' },
  { label: 'Highest Rated', value: 'rating' },
  { label: 'Newest Additions', value: 'new' }
];

window.BOOKS_DATA = BOOKS_DATA;
