import React, { useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { mentalExercisesData } from '../../data/mentalExercisesData';
import '../../styles/about.css';

const MentalExercises = () => {
  const { t, i18n } = useTranslation();
  const isRTL = i18n.language === 'ar';
  const data = mentalExercisesData[i18n.language] || mentalExercisesData['en'];

  useEffect(() => {
    window.scrollTo(0, 0);
  }, []);

  return (
    <div className="about-alzheimer-page container" dir={isRTL ? 'rtl' : 'ltr'}>
      <div className="about-header-wrapper animate-fade-in">
        <div style={{ maxWidth: '750px', margin: '0 auto', textAlign: 'center', position: 'relative', zIndex: 10 }}>
            <span className="about-subtitle">{t('mentalExercises.subtitle')}</span>
            <h1 className="about-title">{t('mentalExercises.title')}</h1>
            <p className="about-desc">{t('mentalExercises.desc')}</p>
        </div>
      </div>

      <div className="alzheimer-nav-cards">
        {data.map((sectionData) => (
          <div 
            key={sectionData.id} 
            className="alz-nav-card glass-card"
            onClick={() => {
              const element = document.getElementById(`section-${sectionData.id}`);
              if (element) {
                const yOffset = -100;
                const y = element.getBoundingClientRect().top + window.pageYOffset + yOffset;
                window.scrollTo({top: y, behavior: 'smooth'});
              }
            }}
          >
            <h3>{sectionData.title}</h3>
            <p>{sectionData.subtitle}</p>
          </div>
        ))}
      </div>



      <div className="alzheimer-vertical-sections">
        {data.map((sectionData, index) => {
          const isOdd = index % 2 !== 0;
          return (
            <section 
              id={`section-${sectionData.id}`}
              key={sectionData.id} 
              className="vertical-section"
            >
              <div className="vertical-section-container">
                <div className={`vertical-section-body ${isOdd ? 'reverse-layout' : ''}`}>
                  <div className="vertical-section-content">
                    <div className="side-title-wrapper">
                      <h2>{sectionData.title}</h2>
                      <p className="section-subtitle">{sectionData.subtitle}</p>
                    </div>
                    
                    {sectionData.content.map((paragraph, idx) => (
                      <div key={idx} className="content-block">
                        <h3>{paragraph.heading}</h3>
                        <p>{paragraph.text}</p>
                        {paragraph.links && (
                          <div className="game-links-container" style={{ display: 'flex', gap: '15px', flexWrap: 'wrap', marginTop: '15px' }}>
                            {paragraph.links.map((game, gIdx) => (
                              <a 
                                key={gIdx}
                                href={game.url} 
                                target="_blank" 
                                rel="noopener noreferrer" 
                                className="game-link-btn" 
                                style={{ 
                                  display: 'inline-flex', alignItems: 'center', justifyContent: 'center', 
                                  padding: '12px 24px', background: 'linear-gradient(135deg, var(--primary), var(--secondary))', 
                                  color: 'white', fontWeight: 'bold', borderRadius: '30px', 
                                  textDecoration: 'none', boxShadow: '0 4px 15px rgba(93, 173, 226, 0.4)',
                                  transition: 'all 0.3s ease'
                                }}
                                onMouseEnter={(e) => { e.currentTarget.style.transform = 'translateY(-3px)'; e.currentTarget.style.boxShadow = '0 8px 25px rgba(93, 173, 226, 0.6)'; }}
                                onMouseLeave={(e) => { e.currentTarget.style.transform = 'translateY(0)'; e.currentTarget.style.boxShadow = '0 4px 15px rgba(93, 173, 226, 0.4)'; }}
                              >
                                🎮 {game.name}
                              </a>
                            ))}
                          </div>
                        )}
                      </div>
                    ))}
                  </div>

                  <div className="vertical-section-visuals">
                    {sectionData.coverImage && (
                      <div className="supp-image-card glass-card main-visual">
                        <img src={sectionData.coverImage} alt={sectionData.title} className="main-visual-img" />
                      </div>
                    )}
                    
                    <p className="section-summary-lead" style={{ marginTop: '1.5rem', padding: '0 1rem', textAlign: 'center', lineHeight: '1.6', fontSize: '1.05rem', color: 'var(--text-main)' }}>
                      {sectionData.summary}
                    </p>
                    
                    {sectionData.images && sectionData.images.filter(img => img.src !== sectionData.coverImage).length > 0 && (
                      <div className="supplementary-images">
                        {sectionData.images.filter(img => img.src !== sectionData.coverImage).map((img, idx) => (
                          <div key={idx} className="supp-image-card glass-card">
                            <img src={img.src} alt={img.caption} />
                            <p className="supp-caption">{img.caption}</p>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              </div>
            </section>
          );
        })}
      </div>

      <div className="video-section-header animate-fade-in" style={{ marginTop: '4rem' }}>
        <p className="goal-info-text">
          <span>{t('mentalExercises.goalInfo')}</span>
        </p>
      </div>

      <div className="video-card-wrapper animate-fade-in" style={{ marginBottom: '4rem' }}>
        <div className="video-card">
          <iframe 
            src="https://www.youtube.com/embed/9nDBY2tH3lI?autoplay=0&controls=1&loop=1&playlist=9nDBY2tH3lI" 
            title="Mental Exercises Intro"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
            allowFullScreen
          ></iframe>
        </div>
      </div>
    </div>
  );
};

export default MentalExercises;
