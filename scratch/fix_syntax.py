with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix lines 171 and 205
text = text.replace(
    '''    if (href && href !== '#' && !href.startsWith('javascript:')) {
      window.location.href = href;
    }
  });
});''',
    '''    if (href && href !== '#' && !href.startsWith('javascript:')) {
      window.location.href = href;
    }
  });
}'''
)

text = text.replace(
    '''        breakpoints: {
          576: {
            slidesPerView: 2,
            spaceBetween: 20,
          },
          992: {
            slidesPerView: 3,
            spaceBetween: 24,
          }
        }
      });
}
    }
  }''',
    '''        breakpoints: {
          576: {
            slidesPerView: 2,
            spaceBetween: 20,
          },
          992: {
            slidesPerView: 3,
            spaceBetween: 24,
          }
        }
      });
    }
  }'''
)

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed syntax in js/custom.js!")
