setInterval(function () {
	$.ajax({
		success: function (data) {
			console.log(data)
			data1 = data['bool_data']

			for (var i = 0; i < data1.length; i++) {

				if (data1[i].value == '1') {
						console.log(data1[i].tag_data);
						$('#' + data1[i].tag_data + '_EMERGENCY').css('fill', 'red')
						$('#' + data1[i].tag_data + '_PAUSE').css('fill', '#ffcc00ff')
					}
			
				else {
					$('#' + data1[i].tag_data + '_EMERGENCY').css('fill', '#ccc')
					$('#' + data1[i].tag_data + '_PAUSE').css('fill', '#ccc')
				}
		}
          
		
		},
		error: function (data) {
			console.log(data)
			if(data.status == 500){
				//setTimeout("window.location=''",3000);
			}
			$(".toasts").html('<div class="jam">Oops! PLC ran into an eroor.</div>')
		},
		timeout: 3000,
    });
}, 3000);