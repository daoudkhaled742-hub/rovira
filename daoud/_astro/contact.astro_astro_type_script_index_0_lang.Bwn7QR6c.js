var e=document.querySelector(`[data-contact]`);e?.addEventListener(`submit`,t=>{t.preventDefault();let n=new FormData(e),r=e=>String(n.get(e)??``).trim(),{whatsapp:i,email:a,greeting:o}=e.dataset,s=`${o} ${r(`name`)}
${r(`topic`)}

${r(`message`)}`,c=t.submitter?.value;c===`whatsapp`&&i?window.open(`https://wa.me/${i}?text=${encodeURIComponent(s)}`,`_blank`,`noopener`):c===`email`&&a&&(location.href=`mailto:${a}?subject=${encodeURIComponent(r(`topic`))}&body=${encodeURIComponent(s)}`)});