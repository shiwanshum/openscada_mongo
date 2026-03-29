$(document).ready(function(){
    $(".tabs-vertical li:first a").addClass("active show");
   
  });
 
   $('.tab_link').click(function(){
      alert("check");
      var abc = document.createElement("div");
        alert("check11");
        abc.innerHTML ='<div class="tab-pane" id="home" role="tabpanel">'
                +'<div class="col-md-6">'
                        +'<div class="card">'
                                +'<nav class="breadcrumb">'
                                    +'<a class="breadcrumb-item" href="#">Pretreatment</a>'
                                    +'<a class="breadcrumb-item" href="#">Zone 1</a>'
                                    +'<a class="breadcrumb-item" href="#">PUS_111</a>'
                                +'</nav>'
                            +'<div class="card-body p-b-0">'
                                  +'<ul class="nav nav-tabs customtab2" role="tablist">'
                                    +'<li class="nav-item"> <a class="nav-link active show" data-toggle="tab" href="#home7" role="tab" aria-selected="true"><span class="hidden-sm-up"><i class="ti-home"></i></span> <span class="hidden-xs-down">Performance</span></a> </li>'
                                    +'<li class="nav-item"> <a class="nav-link" data-toggle="tab" href="#profile7" role="tab" aria-selected="false"><span class="hidden-sm-up"><i class="ti-user"></i></span> <span class="hidden-xs-down">Profile</span></a> </li>'
                                    +'<li class="nav-item"> <a class="nav-link" data-toggle="tab" href="#messages7" role="tab" aria-selected="false"><span class="hidden-sm-up"><i class="ti-email"></i></span> <span class="hidden-xs-down">Messages</span></a> </li>'
                                +'</ul>'
                                +'<div class="tab-content">'
                                    +'<div class="tab-pane active show" id="home7" role="tabpanel">'
                                        +'<div class="p-20">'
                                            +'<h3>Best Clean Tab ever</h3>'
                                            +'<h4>you can use it with the small code</h4>'
                                            +'<p>Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a.</p>'
                                        +'</div>'
                                    +'</div>'
                                    +'<div class="tab-pane p-20" id="profile7" role="tabpanel">2</div>'
                                    +'<div class="tab-pane p-20" id="messages7" role="tabpanel">3</div>'
                                +'</div>'
                            +'</div>'
                        +'</div>'
                    +'</div>'
            +'</div>';
            
                document.getElementById("test").appendChild(abc);    
                
                alert("check1");        
              
    });
             
         
          // alert("Ranged alerted successflly !.");