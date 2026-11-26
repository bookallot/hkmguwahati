with open('css/style.css', 'r', encoding='utf-8') as f:
    text = f.read()

inline_search_css = '''
/* ==========================================================================
   Inline Menu-Positioned Search (No Overlay)
   ========================================================================== */
.hkm-search-wrap {
  position: relative;
  display: inline-flex;
  align-items: center;
  margin-right: 14px;
}

.hkm-search-toggle-btn {
  background: transparent;
  border: 1px solid transparent;
  color: #1e293b;
  font-size: 16px;
  width: 38px;
  height: 38px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  transition: all 0.2s ease;
  line-height: 1;
}

.hkm-search-toggle-btn:hover {
  color: #ea580c;
  background: #fff7ed;
  border-color: #fed7aa;
}

.hkm-search-form {
  display: none;
  align-items: center;
  background: #ffffff;
  border: 1.5px solid #fdba74;
  border-radius: 24px;
  padding: 3px 6px 3px 14px;
  box-shadow: 0 4px 14px rgba(234, 88, 12, 0.12);
  transition: all 0.3s ease;
  width: 260px;
}

.hkm-search-wrap.active .hkm-search-toggle-btn {
  display: none;
}

.hkm-search-wrap.active .hkm-search-form {
  display: flex;
}

.hkm-search-input {
  border: none;
  outline: none;
  background: transparent;
  font-family: 'Urbanist', 'Manrope', sans-serif;
  font-size: 13.5px;
  color: #1e293b;
  width: 100%;
  padding: 4px 6px;
}

.hkm-search-input::placeholder {
  color: #94a3b8;
  font-size: 13px;
}

.hkm-search-submit {
  background: #ea580c;
  color: #ffffff;
  border: none;
  border-radius: 50%;
  width: 30px;
  height: 30px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 12px;
  flex-shrink: 0;
  transition: background 0.2s ease;
}

.hkm-search-submit:hover {
  background: #c2410c;
}

.hkm-search-close {
  background: transparent;
  color: #64748b;
  border: none;
  font-size: 14px;
  cursor: pointer;
  padding: 0 6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  line-height: 1;
}

.hkm-search-close:hover {
  color: #0f172a;
}

/* Attached suggestions dropdown right below menu search bar */
.hkm-search-suggestions {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: 280px;
  background: #ffffff;
  border: 1px solid #fed7aa;
  border-radius: 12px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
  padding: 8px 0;
  z-index: 1050;
  display: none;
}

.hkm-search-suggestions.show {
  display: block;
}

.hkm-search-suggestions-header {
  font-size: 11px;
  text-transform: uppercase;
  font-weight: 700;
  color: #ea580c;
  padding: 4px 14px;
  letter-spacing: 0.5px;
  border-bottom: 1px solid #ffedd5;
  margin-bottom: 4px;
}

.hkm-search-suggestion-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 7px 14px;
  color: #334155;
  text-decoration: none;
  font-size: 13px;
  font-weight: 600;
  transition: background 0.15s ease;
}

.hkm-search-suggestion-item:hover {
  background: #fff7ed;
  color: #ea580c;
}

.hkm-search-suggestion-amt {
  font-size: 11.5px;
  font-weight: 700;
  color: #ea580c;
  background: #ffedd5;
  padding: 2px 6px;
  border-radius: 4px;
}

@media (max-width: 991px) {
  .hkm-search-form {
    width: 200px;
    padding: 2px 4px 2px 10px;
  }
  .hkm-search-input {
    font-size: 12.5px;
  }
  .hkm-search-suggestions {
    width: 230px;
    right: 0;
  }
}
'''

if 'Inline Menu-Positioned Search (No Overlay)' not in text:
    text += '\n' + inline_search_css
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Added inline search CSS to css/style.css!")
else:
    print("Already in style.css")
