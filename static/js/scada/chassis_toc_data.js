$(document).ready( function () {
setInterval(function(){
	$.ajax({
            type: "GET",
            url: "/scada/chassis_toc_data/",
            success: function (data) {
               console.log(data);
               }
           });
}, 1000);

} );
