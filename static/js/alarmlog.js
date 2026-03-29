




function play() {

  setInterval(function(){
    const cells = document.getElementById("responsive-table").querySelectorAll("td");
    Array.prototype.forEach.call(cells, function(item){
      if (item.innerHTML.indexOf("P1") != -1) {
        item.parentElement.classList.add('fault');
      } else if (item.innerHTML.indexOf("P2") != -1) {
        item.parentElement.classList.add('warning');
      }else if (item.innerHTML.indexOf("P3") != -1) {
        item.parentElement.classList.add('info');
      }else if (item.innerHTML.indexOf("P4") != -1) {
        item.parentElement.classList.add('general');
      }

    })

  },500);
}

//
// $(".ack").click(function() {
//   alert("clicked");
//   $("#alarm-log-modal").modal("show");
//   var log_id = $("#log_id").val($(this).closest('tr').children()[13].textContent).val(); //getting id from row from array of alarm log data
//   var i_o =$("#i_o").val($(this).closest('tr').children()[3].textContent).val(); //getting i_o_id of row from array of alarm log data
//   var priority =$("#priority").val($(this).closest('tr').children()[1].textContent).val();
//   var zone =$("#zone").val($(this).closest('tr').children()[2].textContent).val();
//   var text = $('#a_t').val($(this).closest('tr').children()[4].textContent).val();
//
//
// });
//




// setInterval(function(){
//     window.location.reload(1);
//   },1000);
