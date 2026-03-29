;$(".sidebartoggler ").click(function(){if(document.getElementById('lftside').style.overflowX=="visible"){$('#logo-light').hide();$('#test').hide();}
else{$('#logo-light').show();$('#test').show();}});$(document).ready(function(){$('#test').hide();})
if($(window).width()==1166||$(window).width()<1166){$('#logo-light').show();}else if($(window).width()>1166){$('#logo-light').hide();}