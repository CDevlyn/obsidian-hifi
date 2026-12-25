"""Builds theme.css from css/*.css: puts the fonts and tiles inline and expands @glass."""
import re,base64,glob,os,sys,json
root=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1]
MIME={'woff2':'font/woff2','webp':'image/webp'}
# everything that has to change for text and icons on black glass, listed once
GLASS=""" --text-normal: var(--hf-print); --text-muted: var(--hf-print-2); --text-faint: var(--hf-print-3); --text-accent: var(--hf-fm); --text-accent-hover: #fff; --text-error: var(--hf-red);
  --icon-color: var(--hf-print-2); --icon-color-hover: #fff; --icon-color-focused: #fff; --icon-color-active: var(--hf-fm); --link-color: var(--hf-fm); --link-external-color: var(--hf-fm);
  --background-primary: var(--hf-black); --background-primary-alt: #26241f; --background-secondary: #26241f; --background-modifier-hover: rgba(255,255,255,.1); --background-modifier-active-hover: rgba(255,255,255,.14); --background-modifier-border: rgba(255,255,255,.17); --background-modifier-border-hover: rgba(255,255,255,.28); --background-modifier-border-focus: var(--hf-fm); --background-modifier-form-field: #0f0e0d;
  --interactive-accent: var(--hf-fm); --interactive-normal: #34322e; --interactive-hover: #403d38; --hotkey-background: rgba(255,255,255,.12); --search-icon-color: var(--hf-print-2); --search-clear-button-color: var(--hf-print-2); --caret-color: #fff;
  --tag-color: var(--hf-am); --tag-background: rgba(255,255,255,.09); --nav-item-color: var(--hf-print-2); --nav-item-color-hover: #fff; --collapse-icon-color: var(--hf-print-2);
  --color-red: #ff7a64; --color-orange: #f2a24a; --color-yellow: #e6c65c; --color-green: #86d063; --color-cyan: #74c7b8; --color-blue: #8fb6cf; --color-purple: #c0a1cb; --color-pink: #e6939f;
  --code-normal: var(--hf-print); --code-comment: #96918a; --code-function: #f7d9a8; --code-keyword: #f2a24a; --code-operator: #c9c4b9; --code-property: #8fb6cf; --code-punctuation: #b3aea3; --code-string: #86d063; --code-tag: #ff8b76; --code-value: #d9bbe2; --code-important: #ff8b76"""
css='\n'.join(open(f).read() for f in sorted(glob.glob(root+'/css/*.css')))
css=re.sub(r'@asset\(([\w.]+)\)',lambda m:'data:%s;base64,%s'%(MIME[m[1].split('.')[-1]],base64.b64encode(open(f'{root}/assets/{m[1]}','rb').read()).decode()),css)
css=css.replace('@glass;',GLASS.strip()+';')
os.makedirs(out,exist_ok=True); open(out+'/theme.css','w').write(css)
print(len(css)//1024,'KB')
