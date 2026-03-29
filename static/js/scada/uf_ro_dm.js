setInterval(function () {
	$.ajax({
		success: function (data) {
			console.log(data)
			data1 = data['bool_data']
			for (var i = 0; i < data1.length; i++) {
				if (data1[i].status_type == 'FAULT' && data1[i].value == true) {
					if (data1[i].value == true) {
						
						$('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'red')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'red')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'red')
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_2').css('fill', '#ccc')
						
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}
				}
				else if (data1[i].status_type == 'RUNNING' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_1').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_2').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').addClass('gear_animation')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'limegreen')
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_2').css('fill', '#ccc')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						$('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}

				} 
				

				else if (data1[i].status_type == 'LOW') {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id).html('LOW').css('fill', 'orange')
						$('#' + data1[i].tag_id.toLowerCase() + '_o1').addClass('orange_low')
						
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'orange')
					} else if(data1[i].value == false) {
						

					}

				} 

				else if (data1[i].status_type == 'HIGH') {
					if (data1[i].value == true) {
						$('#' + data1[i].tag_id).html('HIGH').css('fill', 'red')
						$('#' + data1[i].tag_id.toLowerCase() + '_o1').addClass('orange')
						$('#' + data1[i].tag_id.toLowerCase()).css('fill', 'red')
					} else {
						

					}

				} 
				else if (data1[i].status_type == 'OPEN' && data1[i].value == true) {
					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_a').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_b').css('fill', 'limegreen')
						$('#' + data1[i].tag_id.toLowerCase() + '_close').css('display', 'none')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'block')
					
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', 'limegreen')
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', 'limegreen')
					} else {
						$('#' + (data1[i].tag_id).toLowerCase() + '_a').css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_b').css('fill', '#ccc')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'none')
						$('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						$('#' + (data1[i].tag_id).toLowerCase() + '_1').css('fill', '#ccc')

					}

				}
				
				else if (data1[i].status_type == 'CLOSE' && data1[i].value == true) {

					if (data1[i].value == true) {
						$('#' + data1[i].tag_id.toLowerCase() + '_close').css('display', 'block')
						$('#' + data1[i].tag_id.toLowerCase() + '_open').css('display', 'none')
						
					} else {
						// $('#' + (data1[i].tag_id).toLowerCase()).css('fill', '#ccc')
						// $('#' + data1[i].tag_id.toLowerCase() + '_3').removeClass('gear_animation')

					}

				}

			
			


            }
            

		},
		error: function (data) {
			
			console.log(data, 'error')
			if(data.status == 500){
				//setTimeout("window.location=''",3000);
			}
		
			$(".toasts").html('<div class="jam">Oops! PLC ran into an error.</div>')
		},
		timeout: 3000,
    });
}, 3000);
