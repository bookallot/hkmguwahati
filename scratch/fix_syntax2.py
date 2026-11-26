with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
'''    if (href && href !== '#' && !href.startsWith('javascript:')) {
      window.location.href = href;
    }
  });
}

/* HKM Initiatives Carousel Initialization''',
'''    if (href && href !== '#' && !href.startsWith('javascript:')) {
      window.location.href = href;
    }
  });
  });
}

/* HKM Initiatives Carousel Initialization'''
)

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed closing brackets in custom.js")
