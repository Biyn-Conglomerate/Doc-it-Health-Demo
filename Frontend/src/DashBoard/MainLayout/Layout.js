import * as React from "react";
import { styled, useTheme } from "@mui/material/styles";
import Box from "@mui/material/Box";
import MuiDrawer from "@mui/material/Drawer";
import MuiAppBar from "@mui/material/AppBar";
import Toolbar from "@mui/material/Toolbar";
import List from "@mui/material/List";
import CssBaseline from "@mui/material/CssBaseline";
import Divider from "@mui/material/Divider";
import IconButton from "@mui/material/IconButton";
import MenuIcon from "@mui/icons-material/Menu";
import ChevronLeftIcon from "@mui/icons-material/ChevronLeft";
import ChevronRightIcon from "@mui/icons-material/ChevronRight";
import Collapse from "@mui/material/Collapse";
import ListItemButton from "@mui/material/ListItemButton";
import ListItemIcon from "@mui/material/ListItemIcon";
import ListItemText from "@mui/material/ListItemText";
import {
  Avatar,
  Button,
  Menu,
  MenuItem,
  Tooltip,
  Typography,
} from "@mui/material";
import logo from "../../OPD/assets/Images/logo1.png";
import drawerLogo from "../../OPD/assets/Images/logo.png";
import flag from "../../OPD/assets/Images/flag.png";
import bed from "../../OPD/assets/Images/bed.svg";
import doctorProfilePic from "../../OPD/assets/Images/DoctorProfile.jpg";
import CropFreeRoundedIcon from "@mui/icons-material/CropFreeRounded";
import NotificationsActiveOutlinedIcon from "@mui/icons-material/NotificationsActiveOutlined";
import AppsOutlinedIcon from "@mui/icons-material/AppsOutlined";
import KeyboardArrowUpOutlinedIcon from "@mui/icons-material/KeyboardArrowUpOutlined";
import KeyboardArrowDownOutlinedIcon from "@mui/icons-material/KeyboardArrowDownOutlined";
import ModulesPopup from "./ModulesPopup";

import {
  BrowserRouter,
  Link,
  Navigate,
  Route,
  Routes,
  Redirect,
  useLocation,
  useNavigate,
} from "react-router-dom";
import DashboardPage from "../DashboardPage";
import GlobalSearchBar from "./GlobalSearchBar";
const PatientRegistrationForm = React.lazy(() => import("../../OPD/components/Patient Registration Form/PatientRegistrationForm"));
const QuickRegistrationForm = React.lazy(() => import("../../OPD/components/Quick Registration/QuickRegistrationForm"));
const RegisterPatientList = React.lazy(() => import("../../OPD/components/Patient List/RegisterPatientList"));
const VisitPatientList = React.lazy(() => import("../../OPD/components/Patient List/VisitPatientList"));
const AppointmentPage = React.lazy(() => import("../../OPD/components/AppointmentPage/AppointmentPage"));
const AppointmentList = React.lazy(() => import("../../OPD/components/AppointmentList/AppointmentList"));
const EMR = React.lazy(() => import("../../OPD/components/emr/EMR"));
import { useEffect } from "react";
import {
  getGlobalSearchOption,
  getSidebarIcon,
  getSidebarMenus,
} from "../services/sidebarMenuService/sidebarMenuService";
import Login from "../../LoginComponent/Login/Login";
import { logoutservice } from "../../LoginComponent/services/loginServices";
import { baseUrl } from "../http-common";

const OPDBill = React.lazy(() => import("../../Billing/Components/OpdBill/OPDBill"));
const Country = React.lazy(() => import("../../master/components/area/Country"));
const State = React.lazy(() => import("../../master/components/area/State"));
const District = React.lazy(() => import("../../master/components/area/District"));
const Taluka = React.lazy(() => import("../../master/components/area/Taluka"));
const City = React.lazy(() => import("../../master/components/area/City"));
const Pincode = React.lazy(() => import("../../master/components/area/Pincode"));
const Area = React.lazy(() => import("../../master/components/area/Area"));

const Organization = React.lazy(() => import("../../master/components/organization/Organization"));
const Unit = React.lazy(() => import("../../master/components/organization/Unit"));

const Department = React.lazy(() => import("../../master/components/organization/Department"));
const SubDepartment = React.lazy(() => import("../../master/components/organization/SubDepartment"));
const Gender = React.lazy(() => import("../../master/components/gender/Gender"));
const IdProofInfo = React.lazy(() => import("../../master/components/idproofinfo/IdProofInfo"));
const PatientCategory = React.lazy(() => import("../../master/components/patientcategory/PatientCategory"));
const TypeOfAppointment = React.lazy(() => import("../../master/components/appointment/TypeOfAppointment"));
const ReferBy = React.lazy(() => import("../../master/components/referral/ReferBy"));
const WeekDay = React.lazy(() => import("../../master/components/scheduling/weekday/WeekDay"));

//Add OPD EMR - ICDCode , Instruction , Complaints
const ICDCode = React.lazy(() => import("../../master/components/opd/icdcode/ICDCode"));
const Complaint = React.lazy(() => import("../../master/components/opd/complaint/Complaint"));
const Instruction = React.lazy(() => import("../../master/components/opd/instruction/Instruction"));
const DoctorAdvice = React.lazy(() => import("../../master/components/opd/doctoradvice/DoctorAdvice"));
const Allergy = React.lazy(() => import("../../master/components/opd/allergy/Allergy"));
const DoseFrequency = React.lazy(() => import("../../master/components/opd/dosefrequency/DoseFrequency"));
const Drug = React.lazy(() => import("../../master/components/pharmacy/drugs/Drug"));
const Symptoms = React.lazy(() => import("../../master/components/opd/symptoms/Symptoms"));
const Vital = React.lazy(() => import("../../master/components/opd/vital/Vital"));
const PatientEngagement = React.lazy(() => import("../../master/components/opd/patientengagement/PatientEngagement"));
const PrescriptionRoute = React.lazy(() => import("../../master/components/opd/route/PrescriptionRoute"));
const ModalityMaster = React.lazy(() => import("../../master/components/lims/radiology/modalitymaster/ModalityMaster"));

const Cabin = React.lazy(() => import("../../master/components/organization/Cabin"));

const Company = React.lazy(() => import("../../master/components/organization/Company"));
const ReferType = React.lazy(() => import("../../master/components/referral/ReferType"));
const AppointmentBookingSource = React.lazy(() => import("../../master/components/appointment/AppointmentBookingSource"));

const EmergencyPatient = React.lazy(() => import("../../OPD/components/emergency/EmergencyPatient"));
const Emergency = React.lazy(() => import("../../emergency/Emergency"));

const PatientPrefix = React.lazy(() => import("../../master/components/prefix/Prefix"));
const EmployeeType = React.lazy(() => import("../../master/components/usermanagement/employees/employeetype/EmployeeType"));

//import billing
const Payment = React.lazy(() => import("../../master/components/billing/paymenttype/Payment"));
const Tariff = React.lazy(() => import("../../master/components/billing/tariff/Tariff"));
const Group = React.lazy(() => import("../../master/components/billing/group/Group"));
const SubGroup = React.lazy(() => import("../../master/components/billing/subgroup/SubGroup"));
const DiscountDetails = React.lazy(() => import("../../master/components/billing/discountdetails/DiscountDetails"));
import Breadcrumbs from "./Breadcrumbs";
import { useDispatch, useSelector } from "react-redux";

import { logout } from "../../authentication/slices/auth";
import EventBus from "../../authentication/EventBus";
const Class = React.lazy(() => import("../../master/components/billing/class/Class"));

// import Service Master
const ServiceCreation = React.lazy(() => import("../../master/components/billing/service/components/serviceCreation/ServiceCreation"));
const ServiceListing = React.lazy(() => import("../../master/components/billing/service/components/serviceListing/ServiceListings"));

const EmployeeMaster = React.lazy(() => import("../../master/components/usermanagement/employees/employeemaster/EmployeeMaster"));
const EmployeeList = React.lazy(() => import("../../master/components/usermanagement/employees/employeelist/EmployeeList"));

const AssignFunctionality = React.lazy(() => import("../../master/components/usermanagement/assignfunctionality/AssignFunctionality"));
const AssignFunctionalityCards = React.lazy(() => import("../../master/components/usermanagement/assignfunctionality/AssignFunctionalityCards"));
const Block = React.lazy(() => import("../../master/components/organization/infrastructure/components/block/Block"));
const Floor = React.lazy(() => import("../../master/components/organization/infrastructure/components/floor/Floor"));
const DischargeType = React.lazy(() => import("../../master/components/organization/infrastructure/components/dischargeType/DischargeType"));
const Ward = React.lazy(() => import("../../master/components/organization/infrastructure/components/ward/Ward"));
const Room = React.lazy(() => import("../../master/components/organization/infrastructure/components/room/Room"));

const Refund = React.lazy(() => import("../../Billing/Components/refund/Refund"));
const PatientAdvance = React.lazy(() => import("../../Billing/Components/patientAdvance/PatientAdvance"));

const Bed = React.lazy(() => import("../../master/components/organization/infrastructure/components/bed/Bed"));

const Scheduling = React.lazy(() => import("../../master/components/scheduling/Scheduling"));
const ScheduleListing = React.lazy(() => import("../../master/components/scheduling/ScheduleListing"));

// import AdmissionList from "../../IPD/components/admissionList/AdmissionList";
// import AdmissionTabs from "../../IPD/components/admissonForm/AdmissionTabs";

const RadioTemplate = React.lazy(() => import("../../master/components/lims/radiology/RadioTemplate"));
const Role = React.lazy(() => import("../../master/components/usermanagement/roles/Role"));
const Users = React.lazy(() => import("../../master/components/usermanagement/employees/users/Users"));
const IPDCharge = React.lazy(() => import("../../Billing/Components/ipdCharges/IPDCharge"));
// import PatientTransfer from "../../IPD/components/patienttransfer/PatientTransfer";
const PaymentSettlement = React.lazy(() => import("../../Billing/Components/paymentsettelment/PaymentSettlement"));
const CompanySettlement = React.lazy(() => import("../../Billing/Components/companysettelment/CompanySettelment"));
const InvestigationPrint = React.lazy(() => import("../../reportPrints/emr/investigationPrint/InvestigationPrint"));
const PrescriptionPrint = React.lazy(() => import("../../reportPrints/emr/priscriptionPrint/PrescriptionPrint"));
const Category = React.lazy(() => import("../../master/components/lims/pathology/category/Category"));
const Parameter = React.lazy(() => import("../../master/components/lims/pathology/parameter/Parameter"));
const ParameterUnit = React.lazy(() => import("../../master/components/lims/pathology/parameterUnit/ParameterUnit"));
const Template = React.lazy(() => import("../../master/components/lims/pathology/template/Template"));
const Antibiotic = React.lazy(() => import("../../master/components/lims/pathology/antibiotic/Antibiotic"));
const PathologistList = React.lazy(() => import("../../master/components/lims/pathology/pathologistList/PathologistList"));
const Machine = React.lazy(() => import("../../master/components/lims/pathology/machine/Machine"));
const OTTable = React.lazy(() => import("../../master/components/operationtheater/ottable/OTTable"));
const Anesthesia = React.lazy(() => import("../../master/components/operationtheater/anesthesia/Anesthesia"));
// import Consent from "../../master/components/operationtheater/consent/Consent";
const OperationStatus = React.lazy(() => import("../../master/components/operationtheater/operationstatus/OperationStatus"));
const OtTheater = React.lazy(() => import("../../master/components/operationtheater/ottheater/OtTheater"));
const PostOperativeInstruction = React.lazy(() => import("../../master/components/operationtheater/postoperativeinstruction/PostOperativeInstruction"));
const PreOperativeInstruction = React.lazy(() => import("../../master/components/operationtheater/preoperativeinstruction/PreOperativeInstruction"));
const ProcedureType = React.lazy(() => import("../../master/components/operationtheater/proceduretype/ProcedureType"));
const MachineParameter = React.lazy(() => import("../../master/components/lims/pathology/machineParameter/MachineParameter"));
const Organism = React.lazy(() => import("../../master/components/lims/pathology/organism/Organism"));
const TestDetails = React.lazy(() => import("../../master/components/lims/pathology/testDetails.js/TestDetails"));
const TestCreation = React.lazy(() => import("../../master/components/lims/radiology/testCreation/TestCreation"));
const PathologyProfile = React.lazy(() => import("../../master/components/lims/pathology/pathologyProfile/PathologyProfile"));
const PathologyMachineParameterLinking = React.lazy(() => import("../../master/components/lims/pathology/machineParameterLinking/PathologyMachineParameterLinking"));
// import PatientDischargeCancel from "../../IPD/components/patientDischargeCancel/PatientDischargeCancel";
const DoctorListing = React.lazy(() => import("../../master/components/scheduling/DoctorListing"));
const ClinicalCareChart = React.lazy(() => import("../../IPD/nursing/clinicalcarechart/ClinicalCareChart"));
const DrugAdministrationChart = React.lazy(() => import("../../IPD/nursing/drugAdministrationChart/DrugAdministrationChart"));
const BedAllocation = React.lazy(() => import("../../IPD/components/bedallowcation/BedAllocation"));
const BedAllowModal = React.lazy(() => import("../../IPD/components/bedallowcation/BedAllowModal"));
// import BedAllocationCards from "../../IPD/components/bedSelectionsCards/BedAllocationCards";
// import TestDetails from "../../LIMS/Pathology/components/testDetails.js/TestDetails";
const WorkOrder = React.lazy(() => import("../../LIMS/Pathology/components/workOrderGeneration/WorkOrder"));
const SampleCollection = React.lazy(() => import("../../LIMS/Pathology/components/sampleCollection/SampleCollection"));
const WorkOrderView = React.lazy(() => import("../../LIMS/Pathology/components/workOrderView/WorkOrderView"));
const WorkOrderViewRad = React.lazy(() => import("../../LIMS/Radiology/components/workOrderView/WorkOrderView"));
const ReportDetails = React.lazy(() => import("../../LIMS/Pathology/components/reportDetails/ReportDetails"));
const WorkOrderStatus = React.lazy(() => import("../../LIMS/Pathology/components/workOrderStatus/WorkOrderStatus"));
const AdmissionForm = React.lazy(() => import("../../IPD/components/admission/admissionform/AdmissionForm"));
const AdmissionList = React.lazy(() => import("../../IPD/components/admission/admissionlist/AdmissionList"));
const BedTransfer = React.lazy(() => import("../../IPD/components/bedtransfer/BedTransfer"));
import PageNotFound from "../pageUnavailable/PageNotFound";
import LoadingSpinner from "../../Common Components/loadingspinner/loadingSpinner";
const ServicesRateMatrix = React.lazy(() => import("../../master/components/billing/service/ot/ServiceRateMatrix"));
const Reports = React.lazy(() => import("../../Reports/Reports"));
const PharmacySales = React.lazy(() => import("../../pharmacy/counterCell/CounterSales"));
const OTBooking = React.lazy(() => import("../../IPD/OT/OTBooking/OTBooking"));
//Import Inventory
const PurchaseEnquiry = React.lazy(() => import("../../Inventory/Components/PurchaseEnquiry/PurchaseEnquiry"));
const PurchaseQuotation = React.lazy(() => import("../../Inventory/Components/PurchaseQuotation/PurchaseQuotation"));
// import OTSchedualing from "../../OT/OTSchedualing";
const PurchasOrder = React.lazy(() => import("../../Inventory/Components/purchasorder/PurchasOrder"));
const IncomeReports = React.lazy(() => import("../../Reports/IncomeReports"));
const BillCancellation = React.lazy(() => import("../../Billing/Components/BillCancellation/BillCancellation"));
const RefundPage = React.lazy(() => import("../../Billing/Components/RefundPage/RefundPage"));
const BillSettlement = React.lazy(() => import("../../Billing/Components/BillSettlement/BillSettlement"));
const StoreIndent = React.lazy(() => import("../../Inventory/Components/storeIndent/StoreIndent"));
const OTConsent = React.lazy(() => import("../../IPD/OT/otconsent/OTConsent"));
const IssueReturnIndent = React.lazy(() => import("../../Inventory/Components/requisition/IssueReturnIndent"));
const OTBookingList = React.lazy(() => import("../../IPD/OT/OTListing/components/OTBookingList"));
//New Component Import
const ConsentMaster = React.lazy(() => import("../../master/components/operationtheater/ot/ConsentMaster"));
const InPatientIssue = React.lazy(() => import("../../pharmacy/inpatientissue/InPatientIssue"));

const PatientBillInfo = React.lazy(() => import("../../Billing/Components/PatientBillInfo/PatientBillInfo"));
const PackageCreation = React.lazy(() => import("../../master/components/billing/packages/PackageCreation"));
const CategoryRateMatrix = React.lazy(() => import("../../master/components/billing/service/ot/category-rate-matrix/CategoryRateMatrix"));
const IpdEmr = React.lazy(() => import("../../IPD/components/ipdemr/IpdEmr"));
const IPDCharges = React.lazy(() => import("../../IPD/components/ipdCharges/IPDCharges"));
const StockAdjustment = React.lazy(() => import("../../pharmacy/counterCell/StockAdjustment"));
const ExpiryAdjustment = React.lazy(() => import("../../pharmacy/counterCell/ExpiryAdjustment"));
const MrpAdjustment = React.lazy(() => import("../../pharmacy/counterCell/MrpAdjustment"));
const StoreStockMinMax = React.lazy(() => import("../../pharmacy/counterCell/StoreStockMinMax"));

//Import House Keeping
const WasteBagTransaction = React.lazy(() => import("../../HouseKeeping/Components/WasteBagTransaction"));
const IPDBill = React.lazy(() => import("../../Billing/Components/IPDBill/IPDBill"));
// const reportsRoutes = [
//   {
//     routerLink:'/reports/opd',
//     module:'Reports'
//   },{
//     routerLink:'/reports/appointments',
//     module:'Reports'
//   },{
//     routerLink:'/reports/transactionRevenue',
//     module:'Reports'
//   },
// ]
const drawerWidth = 250;

const openedMixin = (theme) => ({
  width: drawerWidth,
  transition: theme.transitions.create("width", {
    easing: theme.transitions.easing.sharp,
    duration: theme.transitions.duration.enteringScreen,
  }),
  overflowX: "hidden",
});

const closedMixin = (theme) => ({
  transition: theme.transitions.create("width", {
    easing: theme.transitions.easing.sharp,
    duration: theme.transitions.duration.leavingScreen,
  }),
  overflowX: "hidden",
  width: `calc(${theme.spacing(7)} + 1px)`,
  [theme.breakpoints.up("sm")]: {
    width: `calc(${theme.spacing(7)} + 1px)`,
  },
});

const DrawerHeader = styled("div")(({ theme }) => ({
  display: "flex",
  alignItems: "center",
  justifyContent: "flex-end",
  padding: theme.spacing(0, 1),
  // necessary for content to be below app bar
  ...theme.mixins.toolbar,
}));

const AppBar = styled(MuiAppBar, {
  shouldForwardProp: (prop) => prop !== "open",
})(({ theme, open }) => ({
  zIndex: theme.zIndex.drawer + 1,
  transition: theme.transitions.create(["width", "margin"], {
    easing: theme.transitions.easing.sharp,
    duration: theme.transitions.duration.leavingScreen,
  }),
  ...(open && {
    marginLeft: drawerWidth,
    width: `calc(100% - ${drawerWidth}px)`,
    transition: theme.transitions.create(["width", "margin"], {
      easing: theme.transitions.easing.sharp,
      duration: theme.transitions.duration.enteringScreen,
    }),
  }),
}));

const Drawer = styled(MuiDrawer, {
  shouldForwardProp: (prop) => prop !== "open",
})(({ theme, open }) => ({
  width: drawerWidth,
  flexShrink: 0,
  whiteSpace: "nowrap",
  boxSizing: "border-box",
  ...(open && {
    ...openedMixin(theme),
    "& .MuiDrawer-paper": openedMixin(theme),
  }),
  ...(!open && {
    ...closedMixin(theme),
    "& .MuiDrawer-paper": closedMixin(theme),
  }),
}));

export default function Layout() {
  //modal bedallocation
  const [openBed, setOpenBed] = React.useState(false);
  const handleOpenBed = () => setOpenBed(true);
  const handleCloseBed = () => setOpenBed(false);

  const [fullScreen, setFullScreen] = React.useState(false);
  const [openMenu, setOpenMenu] = React.useState({});
  const [searchValue, setSearchValue] = React.useState("");
  const [anchorElUser, setAnchorElUser] = React.useState(null);
  const [sideBarMenus, setSideBarMenus] = React.useState({ result: [] });
  const [login, setLogin] = React.useState(null);
  const [username, setUsername] = React.useState();
  const [routerLinks, setRouterLinks] = React.useState([]);
  const [isValidLink, setIsValidLink] = React.useState(false);
  const [spinner, setSpinner] = React.useState(true);
  const [options, setOptions] = React.useState();
  const [selectedValue, setSelectedValue] = React.useState(null);

  const [modalOpen, setModalOpen] = React.useState(false);
  const [reportsRoutes, setReportsRoutes] = React.useState([]);

  const { user: currentUser } = useSelector((state) => state.auth);
  const dispatch = useDispatch();

  const logOut = React.useCallback(() => {
    // console.log("1111111111");
    dispatch(logout());
    setOpenMenu(false);
  }, [dispatch]);

  //Check Local Storage
  useEffect(() => {
    // const loginStatus = localStorage.getItem("loginStatus");
    if (currentUser) {
      console.log("Login ");
      setLogin(false);
    } else {
      console.log("Not Login");
      setLogin(true);
    }

    EventBus.on("logout", () => {
      logOut();
    });

    return () => {
      EventBus.remove("logout");
    };
  }, [currentUser, logOut]);

  const handleOpen = () => setModalOpen(true);
  const handleClose = () => {
    setModalOpen(false);
    setSearchValue("");
  };

  const handleOpenUserMenu = (event) => {
    setAnchorElUser(event.currentTarget);
  };

  const handleCloseUserMenu = () => {
    setAnchorElUser(null);
  };

  const theme = useTheme();
  const [open, setOpen] = React.useState(false);

  const handleDrawerOpen = () => {
    setOpen(true);
  };

  const handleDrawerClose = () => {
    setOpen(false);
    setOpenMenu(false);
  };

  const fullscreenDrawer = () => {
    setFullScreen(!fullScreen);
    // console.log(fullScreen);
    if (fullScreen === true) {
      document.body.requestFullscreen();
    } else {
      document.exitFullscreen();
    }
  };

  const handleClick = (param) => {
    setOpenMenu((prevState) => {
      // console.log("prev", prevState);
      return { ...prevState, [param]: !prevState[param] };
    });
  };

  const handleIconClick = (rowdetails) => {
    // console.log("SideDetails", typeof rowdetails.subMenuFunctionality);
    handleDrawerOpen();
    handleClick(rowdetails.functionality);
  };

  //API for Logout Service
  const handleLogout = () => {
    setAnchorElUser(null);
    // logoutservice()
    //   .then((response) => {
    logOut();
    // console.log(response);
    // localStorage.removeItem("loginToken");
    // localStorage.removeItem("loginStatus");
    localStorage.removeItem("username");
    setLogin(true);
    // })
    // .catch((response) => {
    //   console.log(response);
    // });
  };

  //API to get Sidebar Menu
  const getDrawerMenu = () => {
    // console.log("URL", baseUrl);
    getSidebarMenus()
      .then((response) => {
        setSideBarMenus(response.data);
        const ReportsData = response.data.result.find(
          (o) => o.functionality === "Reports"
        );
        if (ReportsData) {
          setReportsRoutes(ReportsData.subMenuFunctionalityOne);
        }
        setRouterLinks(response.data.components);
        getSidebarIcon(response.data.result);
      })
      .catch((response) => {
        console.log(response);
      });
  };

  let path = useLocation();
  let navigate = useNavigate();

  // useEffect(() => {
  //   console.log("routerLinks", routerLinks);
  //   let obj = routerLinks.find((o) => o.routerLink === path.pathname);
  //   if (routerLinks.length > 0) {
  //     console.log("Obj", path);
  //     if (typeof obj !== "undefined") {
  //       setIsValidLink(true);
  //     } else {
  //       setIsValidLink(false);
  //     }
  //     setSpinner(false);
  //   }
  // }, [routerLinks, path]);

  // const routeComponents = routerLinks.map(({ routerLink, module }, key) => (
  //   <Route exact path={routerLink} element={module} key={key} />
  // ));

  useEffect(() => {
    // setUsername(
    //   localStorage
    //     .getItem("username")
    //     .charAt(0)
    //     .toUpperCase() +
    //     localStorage
    //       .getItem("username")
    //       .slice(1)
    //       .toLowerCase()
    // );
    setUsername(localStorage.getItem("username"));
  }, [username]);

  useEffect(() => {
    let tokenInfo = null;
    if (login !== null || login === false) {
      tokenInfo = localStorage.getItem("loggedUser");
      if (tokenInfo !== null) {
        console.log("Login Statussss1", login);
        getDrawerMenu();
      }
    }
  }, [login]);

  //Handling multiple tab logout
  window.addEventListener("click", (event) => {
    let tokenStatus = localStorage.getItem("loggedUser");
    handleRedirect(tokenStatus);
  });

  const handleRedirect = (tokenDetails) => {
    if (tokenDetails === null) {
      setLogin(true);
    }
  };

  //Global Search Option API
  const handleInputChange = (value) => {
    if (value.length > 0) {
      getGlobalSearchOption(value)
        .then((response) => {
          setOptions(response.data.result);
        })
        .catch((response) => {
          console.log(response);
        });
    }
  };

  //Navigation To List with Searched Value
  useEffect(() => {
    let params;
    if (selectedValue !== null) {
      params = {
        mobileNumber: selectedValue,
      };
      navigate("/opd/patientlist", { state: params });
    }
  }, [selectedValue]);

  return (
    <>
      {login !== null ? (
        login === true ? (
          <Login
            setLogin={setLogin}
            getDrawerMenu={getDrawerMenu}
            setUsername={setUsername}
          />
        ) : (
          <div>
            <Box sx={{ display: "flex" }}>
              <CssBaseline />
              <AppBar position="fixed" open={open}>
                <Toolbar
                  className="text-black bg-white h-7 pl-5"
                  disableGutters
                >
                  <IconButton
                    color="inherit"
                    aria-label="open drawer"
                    onClick={handleDrawerOpen}
                    edge="start"
                    size="large"
                    sx={{
                      ...(open && { display: "none" }),
                    }}
                  >
                    <MenuIcon className="text-orange-500" />
                  </IconButton>
                  {/* <Avatar
                    alt="logo"
                    src={logo}
                    sx={{
                      // paddingY: "2px",
                      width: "20rem",
                      height: "3rem",
                      ...(open && { display: "none" }),
                    }}
                    variant="rounded"
                    className="cursor-pointer"
                  /> */}

                  <img
                    src={logo}
                    alt="logo"
                    className="h-8 ml-2 hover:cursor-pointer"
                    style={{ ...(open && { display: "none" }) }}
                    onClick={() => {
                      navigate("/");
                    }}
                  />
                  {/* <Typography sx={{ ...(open && { display: "none" }) }}>
                    <h6 className="text-[#0B83A5] text-2xl text-center mt-2 ml-2 font-Poppins">
                      Doc<span className="text-orange-500">IT</span>Health
                    </h6>
                  </Typography> */}

                  <div className="w-full mr-4">
                    <div className="flex justify-end space-x-2 lg:space-x-6 items-center">
                      {/* //Global Searchbar// */}
                      <GlobalSearchBar
                        type="button"
                        name="searchableSelect"
                        placeholder="Search"
                        isSearchable={true}
                        dataArray={options}
                        handleInputChange={handleInputChange}
                        onChange={(e) => {
                          console.log("Selected Value", e);
                          if (e !== null) {
                            setSelectedValue(e.mobileNumber);
                          } else {
                            setSelectedValue(null);
                          }
                        }}
                      />
                      <div>
                        <button onClick={handleOpenBed}>
                          <img
                            className="h-5 rounded-sm hover:cursor-pointer"
                            src={bed}
                            alt=""
                          />
                        </button>
                        {openBed ? (
                          <BedAllowModal
                            handleOpen={handleOpenBed}
                            handleClose={handleCloseBed}
                            open={openBed}
                            setOpen={setOpenBed}
                          />
                        ) : null}
                      </div>

                      <AppsOutlinedIcon
                        onClick={handleOpen}
                        className="cursor-pointer"
                      />

                      <CropFreeRoundedIcon
                        onClick={fullscreenDrawer}
                        className="cursor-pointer"
                      />

                      <NotificationsActiveOutlinedIcon
                        color="action"
                        className="cursor-pointer"
                      />

                      <img className="h-5 rounded-sm" src={flag} alt="" />
                      <div className="flex items-center space-x-2">
                        <p className="text-sm font-semibold">
                          {localStorage.getItem("username")}
                        </p>
                      </div>
                      <Box sx={{ flexGrow: 0 }}>
                        <IconButton onClick={handleOpenUserMenu} sx={{ p: 0 }}>
                          <Avatar
                            className="cursor-pointer"
                            alt="profilepic"
                            src={doctorProfilePic}
                            sx={{ width: 35, height: 35 }}
                          />
                        </IconButton>

                        <Menu
                          sx={{ mt: "45px" }}
                          id="menu-appbar"
                          anchorEl={anchorElUser}
                          anchorOrigin={{
                            vertical: "top",
                            horizontal: "right",
                          }}
                          keepMounted
                          transformOrigin={{
                            vertical: "top",
                            horizontal: "right",
                          }}
                          open={Boolean(anchorElUser)}
                          onClose={handleCloseUserMenu}
                        >
                          <MenuItem onClick={handleLogout}>
                            <Typography textAlign="center">Logout</Typography>
                          </MenuItem>
                        </Menu>
                      </Box>
                    </div>
                  </div>
                </Toolbar>
              </AppBar>
              <Drawer variant="permanent" open={open}>
                <div className="sticky bg-white z-50 top-0">
                  <DrawerHeader>
                    <div className="flex mx-auto">
                      {/* <img src={drawerLogo} alt="logo" className="h-8 mx-2" /> */}
                      <img src={logo} alt="logo" className="h-8 ml-8" />
                      {/* <h6 className="text-[#0B83A5] text-2xl text-center mt-2 ml-2 font-Poppins">
                      Doc<span className="text-orange-500">IT</span>Health
                    </h6> */}
                    </div>
                    <IconButton onClick={handleDrawerClose}>
                      {theme.direction === "rtl" ? (
                        <ChevronRightIcon className="bg-orange-500 text-white rounded-full" />
                      ) : (
                        <ChevronLeftIcon className="bg-orange-500 text-white rounded-full" />
                      )}
                    </IconButton>
                  </DrawerHeader>
                  {/* <Divider /> */}
                  <div className={open === true ? "block" : "hidden"}>
                    <div className="flex flex-col items-center mt-2 mb-2">
                      <img
                        src={doctorProfilePic}
                        alt="profile"
                        className="h-16 w-16 border-2 border-white rounded-lg"
                      />
                      <p className="font-bold text-sm">
                        {localStorage.getItem("username")}
                      </p>
                      <p className="font-bold text-xs text-orange-500">
                        {localStorage.getItem("role")}
                      </p>
                    </div>
                  </div>
                  <Divider />
                </div>
                {/* /// Side Bar Menu //// */}
                <List>
                  {sideBarMenus.result.map((row, index) => (
                    <ListItemButton
                      key={index}
                      disableRipple
                      sx={{
                        minheight: 20,
                        justifyContent: open ? "initial" : "center",
                        alignItems: "flex-start",
                        px: 2,
                        "&:hover": {
                          backgroundColor: "white",
                        },
                      }}
                    >
                      <ListItemIcon
                        sx={{
                          minWidth: 0,
                          mr: open ? 1 : "auto",
                          justifyContent: "center",
                        }}
                      >
                        {typeof row.subMenuFunctionalityOne !== "object" ? (
                          <Link to={row.routerLink}>
                            {open === false ? (
                              <Tooltip
                                title={row.functionality}
                                placement="left-start"
                                arrow
                              >
                                <img
                                  src={`${baseUrl}/file${row.drawerMenuPath}`}
                                  alt="icons"
                                  className="h-6 w-6"
                                  onClick={() => handleIconClick(row)}
                                />
                              </Tooltip>
                            ) : (
                              <img
                                src={`${baseUrl}/file${row.drawerMenuPath}`}
                                alt="icons"
                                className="h-6 w-6"
                                onClick={() => handleIconClick(row)}
                              />
                            )}
                          </Link>
                        ) : open === false ? (
                          <Tooltip
                            title={row.functionality}
                            placement="left-start"
                            arrow
                          >
                            <img
                              src={`${baseUrl}/file${row.drawerMenuPath}`}
                              alt="icons"
                              className="h-6 w-6"
                              onClick={() => handleIconClick(row)}
                            />
                          </Tooltip>
                        ) : (
                          <img
                            src={`${baseUrl}/file${row.drawerMenuPath}`}
                            alt="icons"
                            className="h-6 w-6"
                            onClick={() => handleIconClick(row)}
                          />
                        )}
                      </ListItemIcon>
                      <ListItemText sx={{ opacity: open ? 1 : 0 }}>
                        {/* 2nd Level Menu  */}
                        {row.subMenuFunctionalityOne != null ? (
                          <div>
                            <div
                              className="flex justify-between"
                              onClick={() => handleClick(row.functionality)}
                            >
                              <ListItemText>
                                <p className="font-bold text-sm font-Poppins">
                                  {/* Main Menu Name  */}
                                  {row.functionality}
                                </p>
                              </ListItemText>

                              {openMenu[row.functionality] ? (
                                <KeyboardArrowUpOutlinedIcon fontSize="small" />
                              ) : (
                                <KeyboardArrowDownOutlinedIcon fontSize="small" />
                              )}
                            </div>
                            <Collapse
                              in={openMenu[row.functionality]}
                              timeout="auto"
                              unmountOnExit
                            >
                              {row.subMenuFunctionalityOne.map(
                                (item, index) => {
                                  return (
                                    <List
                                      component="div"
                                      disablePadding
                                      key={index}
                                    >
                                      {/* <Link key={index} to={item.routerLink}> */}
                                      <ListItemButton
                                        sx={{
                                          paddingY: "0rem",
                                          backgroundColor: "white",
                                          "&:hover": {
                                            backgroundColor: "white",
                                          },
                                        }}
                                        disableRipple
                                      >
                                        <ListItemText
                                          sx={{ opacity: open ? 1 : 0 }}
                                        >
                                          {item.subMenuFunctionalityTwo !=
                                          null ? (
                                            <div>
                                              <div
                                                className="flex justify-between w-[10.125rem]"
                                                onClick={() =>
                                                  handleClick(
                                                    item.functionality
                                                  )
                                                }
                                              >
                                                <ListItemText
                                                  sx={{ marginLeft: "-1rem" }}
                                                  // onClick={handleDrawerClose}
                                                >
                                                  <p className="font-light text-sm font-Poppins whitespace-normal">
                                                    {item.functionality}
                                                  </p>
                                                </ListItemText>
                                                {openMenu[
                                                  item.functionality
                                                ] ? (
                                                  <KeyboardArrowUpOutlinedIcon fontSize="small" />
                                                ) : (
                                                  <KeyboardArrowDownOutlinedIcon fontSize="small" />
                                                )}
                                              </div>
                                              <Collapse
                                                in={
                                                  openMenu[item.functionality]
                                                }
                                                timeout="auto"
                                                unmountOnExit
                                              >
                                                {item.subMenuFunctionalityTwo.map(
                                                  (item, index) => {
                                                    return (
                                                      <List
                                                        component="div"
                                                        disablePadding
                                                        key={index}
                                                      >
                                                        {/* <Link
                                                            key={index}
                                                            to={item.routerLink}
                                                          > */}
                                                        <ListItemButton
                                                          disableRipple
                                                          sx={{
                                                            paddingY: "0.1rem",
                                                            backgroundColor:
                                                              "white",

                                                            "&:hover": {
                                                              backgroundColor:
                                                                "white",
                                                            },
                                                          }}
                                                        >
                                                          <ListItemText
                                                            sx={{
                                                              marginLeft:
                                                                "-1rem",
                                                            }}
                                                            // onClick={handleDrawerClose}
                                                          >
                                                            {/* //Third Level// */}

                                                            {item.subMenuFunctionalityThree !=
                                                            null ? (
                                                              <div>
                                                                <div
                                                                  className="flex justify-between w-[10.125rem]"
                                                                  onClick={() =>
                                                                    handleClick(
                                                                      item.functionality
                                                                    )
                                                                  }
                                                                >
                                                                  <ListItemText
                                                                    sx={{
                                                                      marginLeft:
                                                                        "-0.5rem",
                                                                    }}
                                                                    // onClick={handleDrawerClose}
                                                                  >
                                                                    <p className="font-light text-sm font-Poppins whitespace-normal">
                                                                      {
                                                                        item.functionality
                                                                      }
                                                                    </p>
                                                                  </ListItemText>
                                                                  {openMenu[
                                                                    item
                                                                      .functionality
                                                                  ] ? (
                                                                    <KeyboardArrowUpOutlinedIcon fontSize="small" />
                                                                  ) : (
                                                                    <KeyboardArrowDownOutlinedIcon fontSize="small" />
                                                                  )}
                                                                </div>
                                                                <Collapse
                                                                  in={
                                                                    openMenu[
                                                                      item
                                                                        .functionality
                                                                    ]
                                                                  }
                                                                  timeout="auto"
                                                                  unmountOnExit
                                                                >
                                                                  {item.subMenuFunctionalityThree.map(
                                                                    (
                                                                      item,
                                                                      index
                                                                    ) => {
                                                                      return (
                                                                        <List
                                                                          component="div"
                                                                          disablePadding
                                                                          key={
                                                                            index
                                                                          }
                                                                        >
                                                                          <Link
                                                                            key={
                                                                              index
                                                                            }
                                                                            to={
                                                                              item.routerLink
                                                                            }
                                                                          >
                                                                            <ListItemButton
                                                                              disableRipple
                                                                              sx={{
                                                                                paddingY:
                                                                                  "0.1rem",
                                                                                backgroundColor:
                                                                                  "white",
                                                                                height:
                                                                                  "auto",
                                                                                "&:hover":
                                                                                  {
                                                                                    backgroundColor:
                                                                                      "white",
                                                                                  },
                                                                              }}
                                                                            >
                                                                              <ListItemText
                                                                                sx={{
                                                                                  marginLeft:
                                                                                    "-1rem",
                                                                                }}
                                                                                // onClick={handleDrawerClose}
                                                                              >
                                                                                <p className="font-light text-sm font-Poppins whitespace-normal">
                                                                                  {
                                                                                    item.functionality
                                                                                  }
                                                                                </p>
                                                                              </ListItemText>
                                                                            </ListItemButton>
                                                                          </Link>
                                                                        </List>
                                                                      );
                                                                    }
                                                                  )}
                                                                </Collapse>
                                                              </div>
                                                            ) : (
                                                              <Link
                                                                to={
                                                                  row.functionality ==
                                                                  "Reports"
                                                                    ? {
                                                                        pathname:
                                                                          item.routerLink,
                                                                        state: {
                                                                          functionalityId:
                                                                            item.id,
                                                                        },
                                                                      }
                                                                    : {
                                                                        pathname:
                                                                          item.routerLink,
                                                                      }
                                                                }
                                                                // {
                                                                //   item.routerLink
                                                                // }
                                                              >
                                                                {/* {console.log("route one or ",row)} */}
                                                                <ListItemButton
                                                                  disableRipple
                                                                  sx={{
                                                                    paddingY: 0,
                                                                    width:
                                                                      "10rem",
                                                                    height:
                                                                      "2rem",
                                                                    backgroundColor:
                                                                      "white",
                                                                    "&:hover": {
                                                                      backgroundColor:
                                                                        "white",
                                                                    },
                                                                  }}
                                                                >
                                                                  <ListItemText
                                                                  // onClick={handleDrawerClose}
                                                                  >
                                                                    <p className="text-sm -ml-4 py-1 h-auto font-Poppins text-ellipsis whitespace-normal">
                                                                      {
                                                                        item.functionality
                                                                      }
                                                                    </p>
                                                                  </ListItemText>
                                                                </ListItemButton>
                                                              </Link>
                                                            )}

                                                            {/* <p className="font-light text-sm font-Poppins">
                                                                {
                                                                  item.functionality
                                                                }
                                                              </p>
                                                              // */}
                                                          </ListItemText>
                                                        </ListItemButton>
                                                        {/* </Link> */}
                                                      </List>
                                                    );
                                                  }
                                                )}
                                              </Collapse>
                                            </div>
                                          ) : (
                                            <Link
                                              to={{ pathname: item.routerLink }}
                                              state={
                                                row.functionality == "Reports"
                                                  ? { functionalityId: item.id }
                                                  : null
                                              }
                                            >
                                              {/* {console.log("route 1 or ",row)}
                                              {console.log("route 1 or ",item.id)} */}
                                              <ListItemButton
                                                disableRipple
                                                sx={{
                                                  paddingY: 0,
                                                  width: "10rem",
                                                  height: "1.9rem",
                                                  backgroundColor: "white",
                                                  "&:hover": {
                                                    backgroundColor: "white",
                                                  },
                                                }}
                                              >
                                                <ListItemText
                                                // onClick={handleDrawerClose}
                                                >
                                                  <p className="text-sm -ml-5 h-auto py-1 font-Poppins text-ellipsis whitespace-normal">
                                                    {item.functionality}
                                                  </p>
                                                </ListItemText>
                                              </ListItemButton>
                                            </Link>
                                          )}
                                        </ListItemText>
                                      </ListItemButton>
                                      {/* </Link> */}
                                    </List>
                                  );
                                }
                              )}
                            </Collapse>
                          </div>
                        ) : (
                          //1st Lavel Menu
                          <Link
                            to={
                              row.functionality !== "Reports"
                                ? {
                                    pathname: row.routerLink,
                                    state: { functionalityId: row.id },
                                  }
                                : { pathname: row.routerLink }
                            }
                            // to={row.routerLink}
                          >
                            <ListItemButton
                              disableRipple
                              sx={{
                                paddingY: "0px",
                                width: "12rem",
                                height: "1rem",
                                backgroundColor: "white",
                                "&:hover": {
                                  marginRight: "0.5rem",
                                  backgroundColor: "white",
                                },
                              }}
                            >
                              <ListItemText
                                sx={{ marginTop: "-10px" }}
                                // onClick={handleDrawerClose}
                              >
                                <p className="font-bold text-sm -ml-5 py-1 h-auto font-Poppins text-ellipsis">
                                  {row.functionality}
                                </p>
                              </ListItemText>
                            </ListItemButton>
                          </Link>
                        )}
                      </ListItemText>
                    </ListItemButton>
                  ))}
                </List>
              </Drawer>

              <Box
                component="main"
                sx={{
                  flexGrow: 1,
                  pt: 1,
                  pr: 1,
                  // ml: 1,
                  overflowX: "hidden",
                  backgroundColor: "rgb(248 250 252)",
                  height: "100vh",
                }}
              >
                {/* {spinner ? (
                  <div className="grid justify-center mt-32">
                    <LoadingSpinner />
                  </div>
                ) : isValidLink === false ? (
                  <PageNotFound />
                ) : ( */}
                <>
                  <Breadcrumbs />
                  <React.Suspense fallback={<div className="flex justify-center items-center h-64"><LoadingSpinner /></div>}>
                  <Routes>
                    {/* DashboardPage */}
                    {/* <Route exact path="/" element={<Login />} /> */}
                    <Route exact path="/" element={<DashboardPage />} />
                    <Route path="/opd">
                      <Route
                        path="/opd/patientregistrationform"
                        element={<PatientRegistrationForm />}
                      />
                      <Route
                        path="/opd/quickregistration"
                        element={<QuickRegistrationForm />}
                      />
                      <Route
                        path="/opd/patientlist"
                        element={
                          <RegisterPatientList routerLinks={routerLinks} />
                        }
                      />
                      <Route
                        path="/opd/visitlist"
                        element={<VisitPatientList />}
                      />
                      <Route path="/opd/emr" element={<EMR />} />
                    </Route>

                    {/* //Admission// */}
                    {/* <Route path="/admission" element={<AdmissionForm />} /> */}

                    <Route path="/appointment">
                      <Route
                        path="/appointment/bookappointment"
                        element={<AppointmentPage />}
                      />
                      <Route
                        path="/appointment/appointmentlist"
                        element={<AppointmentList />}
                      />
                    </Route>
                    <Route path="/pharmacy">
                      <Route
                        path="/pharmacy/inpatientissue"
                        element={<InPatientIssue />}
                      />
                      <Route
                        path="/pharmacy/countersales"
                        element={<PharmacySales />}
                      />
                      <Route
                        path="/pharmacy/stockAdjustment"
                        element={<StockAdjustment />}
                      />
                      <Route
                        path="/pharmacy/expiryAdjustment"
                        element={<ExpiryAdjustment />}
                      />
                      <Route
                        path="/pharmacy/mrpAdjustment"
                        element={<MrpAdjustment />}
                      />
                      <Route
                        path="/pharmacy/storeStockMinMax"
                        element={<StoreStockMinMax />}
                      />
                    </Route>

                    {/* //IPD// */}
                    <Route path="/ipd">
                      <Route
                        path="/ipd/admissionlist"
                        element={<AdmissionList />}
                      />
                      <Route
                        path="/ipd/admission"
                        element={<AdmissionForm />}
                      />
                      <Route
                        path="/ipd/bedtransfer"
                        element={<BedTransfer />}
                      />
                      <Route path="/ipd/charges" element={<IPDCharges />} />

                      {/* <Route
                        path="/ipd/patienttransfer"
                        element={<PatientTransfer />}
                      /> */}
                      {/* <Route
                        path="/ipd/patiendischargecancel"
                        element={<PatientDischargeCancel />}
                      /> */}
                      <Route
                        path="/ipd/bedallocation"
                        element={<BedAllocation />}
                      />
                    </Route>

                    {/* //Clinical// */}
                    <Route path="/ipd">
                      <Route path="/ipd/emr" element={<IpdEmr />} />
                    </Route>

                    {/* OTBooking */}
                    <Route path="/ot">
                      <Route path="/ot/otbooking" element={<OTBooking />} />

                      <Route path="/ot/otconsent" element={<OTConsent />} />

                      <Route
                        path="/ot/otbookinglist"
                        element={<OTBookingList />}
                      />
                    </Route>

                    {/* Billing */}
                    <Route path="/billing">
                      <Route
                        path="/billing/opd"
                        element={<OPDBill drawerOpen={open} />}
                      />
                      <Route
                        path="/billing/ipd"
                        element={<IPDBill drawerOpen={open} />}
                      />
                      <Route
                        path="/billing/billcancellation"
                        element={<BillCancellation drawerOpen={open} />}
                      />
                      <Route
                        path="/billing/refund"
                        element={<RefundPage drawerOpen={open} />}
                      />
                      <Route
                        path="/billing/billsettlement"
                        element={<BillSettlement drawerOpen={open} />}
                      />
                      <Route
                        path="/billing/paymentrefund"
                        element={<Refund />}
                      />
                      <Route path="/billing/class" element={<Class />} />
                      <Route
                        path="/billing/patientadvance"
                        element={<PatientAdvance />}
                      />
                      <Route
                        path="/billing/ipdcharges"
                        element={<IPDCharge />}
                      />
                      <Route
                        path="/billing/paymentsettlement"
                        element={<PaymentSettlement />}
                      />

                      <Route
                        path="/billing/companysettlement"
                        element={<CompanySettlement />}
                      />
                      {/* Service Master */}
                    </Route>

                    {/* LIMS */}
                    <Route path="/lims">
                      <Route path="/lims/pathology">
                        <Route
                          path="/lims/pathology/workOrderGeneration"
                          element={<WorkOrder />}
                        />
                        <Route
                          path="/lims/pathology/sampleCollection"
                          element={<SampleCollection />}
                        />
                        <Route
                          path="/lims/pathology/workOrderView"
                          element={<WorkOrderView />}
                        />

                        <Route
                          path="/lims/pathology/workOrderStatus"
                          element={<WorkOrderStatus />}
                        />
                      </Route>
                      <Route path="/lims/radiology">
                        <Route
                          path="/lims/radiology/workOrderView"
                          element={<WorkOrderViewRad />}
                        />
                      </Route>
                    </Route>

                    <Route
                      path="/masters/organization/blocks"
                      element={<Block />}
                    />

                    <Route
                      path="/masters/organization/organizations"
                      element={<Organization />}
                    />
                    <Route
                      path="/masters/organization/units"
                      element={<Unit />}
                    />
                    <Route
                      path="/masters/organization/subdepartments"
                      element={<SubDepartment />}
                    />
                    <Route
                      path="/masters/referral/refertype"
                      element={<ReferType />}
                    />
                    <Route
                      path="/masters/referral/referby"
                      element={<ReferBy />}
                    />

                    <Route
                      path="/masters/organization/floors"
                      element={<Floor />}
                    />
                    <Route
                      path="/masters/organization/rooms"
                      element={<Room />}
                    />
                    <Route
                      path="/masters/ipd/dischargetype"
                      element={<DischargeType />}
                    />
                    <Route
                      path="/masters/organization/wards"
                      element={<Ward />}
                    />

                    <Route
                      path="/masters/organization/beds"
                      element={<Bed />}
                    />
                    {/* billing */}
                    <Route path="/masters/billing">
                      <Route
                        path="/masters/billing/servicecreation"
                        element={<ServiceCreation />}
                      />
                      <Route
                        path="/masters/billing/servicelisting"
                        element={<ServiceListing />}
                      />
                    </Route>
                    {/* UserManagement */}

                    <Route path="/masters/usermanagement">
                      <Route
                        path="/masters/usermanagement/employee"
                        element={<EmployeeList />}
                      />
                      <Route
                        path="/masters/usermanagement/employeetype"
                        element={<EmployeeType />}
                      />
                      <Route
                        path="/masters/usermanagement/employeemaster"
                        element={<EmployeeMaster />}
                      />
                      <Route
                        path="/masters/usermanagement/assignfunctionalities"
                        element={<AssignFunctionality />}
                        // element={<AssignFunctionalityCards />}
                      />

                      {/* </Route> */}
                      <Route
                        path="/masters/usermanagement/roles"
                        element={<Role />}
                      />
                      <Route
                        path="/masters/usermanagement/employees/users"
                        element={<Users />}
                      />
                    </Route>
                    {/* Add ICDCode , Complaint , Instruction */}
                    <Route path="/masters/opd/icdcode" element={<ICDCode />} />
                    <Route
                      path="/masters/opd/complaint"
                      element={<Complaint />}
                    />
                    <Route
                      path="/masters/opd/instructions"
                      element={<Instruction />}
                    />
                    <Route
                      path="/masters/opd/doctoradvice"
                      element={<DoctorAdvice />}
                    />
                    <Route path="/masters/opd/allergy" element={<Allergy />} />
                    <Route
                      path="/masters/opd/dosefrequency"
                      element={<DoseFrequency />}
                    />
                    <Route
                      path="/masters/opd/symptoms"
                      element={<Symptoms />}
                    />
                    <Route path="/masters/opd/vitals" element={<Vital />} />
                    <Route
                      path="/masters/opd/patientengagement "
                      element={<PatientEngagement />}
                    />
                    <Route
                      path="/masters/opd/route"
                      element={<PrescriptionRoute />}
                    />

                    <Route path="/masters/drug" element={<Drug />} />

                    <Route path="/masters/genders" element={<Gender />} />

                    {/* <Route path="/masters/ot/consentmasters" element={<ConsentMaster />} /> */}

                    <Route
                      path="/masters/area/countries"
                      element={<Country />}
                    />
                    <Route path="/masters/area/state" element={<State />} />
                    <Route
                      path="/masters/area/districts"
                      element={<District />}
                    />
                    <Route path="/masters/area/talukas" element={<Taluka />} />
                    <Route path="/masters/area/cities" element={<City />} />
                    <Route path="/masters/area/pinCode" element={<Pincode />} />
                    <Route path="/masters/area/areas" element={<Area />} />

                    <Route
                      path="/masters/organization/cabins"
                      element={<Cabin />}
                    />
                    <Route
                      path="/masters/billing/discountdetails"
                      element={<DiscountDetails />}
                    />
                    <Route
                      path="/masters/organization/departments"
                      element={<Department />}
                    />
                    <Route
                      path="/masters/appointment/typeofappointments"
                      element={<TypeOfAppointment />}
                    />
                    <Route
                      path="/masters/appointment/appointmentbookingsource"
                      element={<AppointmentBookingSource />}
                    />
                    <Route
                      path="/masters/emergencypatient"
                      element={<EmergencyPatient />}
                    />
                    <Route path="emergency/emergency" element={<Emergency />} />
                    <Route path="masters/prefix" element={<PatientPrefix />} />

                    <Route
                      path="/masters/citizenidproofs"
                      element={<IdProofInfo />}
                    />
                    <Route
                      path="/masters/patientcategory"
                      element={<PatientCategory />}
                    />
                    {/* operation theater masters */}
                    <Route path="/masters/operationtheater">
                      <Route
                        path="/masters/operationtheater/ottable"
                        element={<OTTable />}
                      />
                      <Route
                        path="/masters/operationtheater/anesthesia"
                        element={<Anesthesia />}
                      />

                      {/* <Route
                        path="/masters/operationtheater/consent"
                        element={<Consent />}
                      /> */}
                      <Route
                        path="/masters/operationtheater/operationstatus"
                        element={<OperationStatus />}
                      />

                      <Route
                        path="/masters/operationtheater/ottheater"
                        element={<OtTheater />}
                      />

                      <Route
                        path="/masters/operationtheater/postoperativeinstruction"
                        element={<PostOperativeInstruction />}
                      />

                      <Route
                        path="/masters/operationtheater/preoperativeinstruction"
                        element={<PreOperativeInstruction />}
                      />

                      <Route
                        path="/masters/operationtheater/proceduretype"
                        element={<ProcedureType />}
                      />
                    </Route>

                    {/* LIMS */}
                    <Route path="/masters/lims">
                      {/* Pathology */}
                      <Route path="/masters/lims/pathology">
                        <Route
                          path="/masters/lims/pathology/category"
                          element={<Category />}
                        />
                        <Route
                          path="/masters/lims/pathology/pathologymachineparameterlinking"
                          element={<PathologyMachineParameterLinking />}
                        />
                        <Route
                          path="/masters/lims/pathology/parameter"
                          element={<Parameter />}
                        />
                        <Route
                          path="/masters/lims/pathology/parameterUnit"
                          element={<ParameterUnit />}
                        />
                        <Route
                          path="/masters/lims/pathology/template"
                          element={<Template />}
                        />
                        <Route
                          path="/masters/lims/pathology/antibiotic"
                          element={<Antibiotic />}
                        />
                        <Route
                          path="/masters/lims/pathology/pathologistList"
                          element={<PathologistList />}
                        />
                        <Route
                          path="/masters/lims/pathology/machine"
                          element={<Machine />}
                        />
                        <Route
                          path="/masters/lims/pathology/machineParameter"
                          element={<MachineParameter />}
                        />
                        <Route
                          path="/masters/lims/pathology/organism"
                          element={<Organism />}
                        />
                        <Route
                          path="/masters/lims/pathology/pathologyProfile"
                          element={<PathologyProfile />}
                        />
                        <Route
                          path="/masters/lims/pathology/addTestDetails"
                          element={<TestDetails />}
                        />
                      </Route>
                      <Route path="/masters/lims/radiology">
                        <Route
                          path="/masters/lims/radiology/radiotemplate"
                          element={<RadioTemplate />}
                        />
                        <Route
                          path="/masters/lims/radiology/modalitymaster"
                          element={<ModalityMaster />}
                        />
                        <Route
                          path="/masters/lims/radiology/testCreation"
                          element={<TestCreation />}
                        />
                      </Route>
                    </Route>

                    {/* INVENTORY */}
                    <Route path="/inventory">
                      <Route
                        path="/inventory/purchaseenquiry"
                        element={<PurchaseEnquiry />}
                      ></Route>
                      <Route
                        path="/inventory/purchasequotation"
                        element={<PurchaseQuotation />}
                      ></Route>
                      <Route
                        path="/inventory/purchaseorder"
                        element={<PurchasOrder />}
                      />
                      <Route
                        path="/inventory/storeindent"
                        element={<StoreIndent />}
                      />
                      <Route
                        path="/inventory/issuereturnindent"
                        element={<IssueReturnIndent />}
                      />
                    </Route>

                    {/* Add ICDCode , Complaint , Instruction */}
                    <Route path="/masters/opd/icdcode" element={<ICDCode />} />
                    <Route
                      path="/masters/opd/complaint"
                      element={<Complaint />}
                    />
                    <Route
                      path="/masters/opd/instructions"
                      element={<Instruction />}
                    />
                    <Route
                      path="/masters/opd/doctoradvice"
                      element={<DoctorAdvice />}
                    />

                    <Route path="/masters/opd/allergy" element={<Allergy />} />
                    <Route
                      path="/masters/opd/dosefrequency"
                      element={<DoseFrequency />}
                    />
                    <Route
                      path="/masters/opd/symptoms"
                      element={<Symptoms />}
                    />
                    <Route path="/masters/opd/vitals" element={<Vital />} />
                    <Route
                      path="/masters/opd/route"
                      element={<PrescriptionRoute />}
                    />
                    <Route
                      path="/masters/opd/patientengagement"
                      element={<PatientEngagement />}
                    />

                    <Route path="/masters/drug" element={<Drug />} />

                    <Route path="/masters/genders" element={<Gender />} />
                    <Route
                      path="/masters/area/countries"
                      element={<Country />}
                    />
                    <Route path="/masters/area/state" element={<State />} />
                    <Route
                      path="/masters/area/districts"
                      element={<District />}
                    />
                    <Route path="/masters/area/talukas" element={<Taluka />} />
                    <Route path="/masters/area/cities" element={<City />} />
                    <Route path="/masters/area/pinCode" element={<Pincode />} />
                    <Route path="/masters/area/areas" element={<Area />} />

                    <Route
                      path="/masters/billing/discountdetails"
                      element={<DiscountDetails />}
                    />
                    <Route
                      path="/masters/appointment/typeofappointments"
                      element={<TypeOfAppointment />}
                    />
                    <Route
                      path="/masters/appointment/appointmentbookingsource"
                      element={<AppointmentBookingSource />}
                    />
                    <Route
                      path="/masters/emergencypatient"
                      element={<EmergencyPatient />}
                    />
                    <Route
                      path="/masters/billing/patientcategory"
                      element={<PatientCategory />}
                    />
                    <Route path="masters/billing/class" element={<Class />} />
                    <Route
                      path="masters/billing/paymenttype"
                      element={<Payment />}
                    />
                    <Route path="masters/billing/tariff" element={<Tariff />} />
                    <Route path="masters/billing/group" element={<Group />} />
                    <Route
                      path="masters/billing/subgroup"
                      element={<SubGroup />}
                    />
                    {/* operation theater masters */}
                    <Route path="/masters/operationtheater">
                      <Route
                        path="/masters/operationtheater/ottable"
                        element={<OTTable />}
                      />
                      <Route
                        path="/masters/operationtheater/anesthesia"
                        element={<Anesthesia />}
                      />
                      {/* <Route
                        path="/masters/operationtheater/consent"
                        element={<Consent />}
                      /> */}
                      <Route
                        path="/masters/operationtheater/operationstatus"
                        element={<OperationStatus />}
                      />

                      <Route
                        path="/masters/operationtheater/ottheater"
                        element={<OtTheater />}
                      />

                      <Route
                        path="/masters/operationtheater/postoperativeinstruction"
                        element={<PostOperativeInstruction />}
                      />

                      <Route
                        path="/masters/operationtheater/preoperativeinstruction"
                        element={<PreOperativeInstruction />}
                      />

                      <Route
                        path="/masters/operationtheater/proceduretype"
                        element={<ProcedureType />}
                      />
                    </Route>

                    {/* operation theater masters */}

                    <Route
                      path="/masters/billing/serviceratematrix"
                      element={<ServicesRateMatrix />}
                    />

                    <Route
                      path="/masters/billing/categoryratematrix"
                      element={<CategoryRateMatrix />}
                    />

                    <Route path="/nursing">
                      <Route
                        path="/nursing/clinicalcarechart"
                        element={<ClinicalCareChart />}
                      />
                    </Route>
                    <Route
                      path="/nursing/drugAdministrationChart"
                      // element={<DrugTimeTable />}
                      element={<DrugAdministrationChart />}
                    />
                    {/* Scheduling */}
                    <Route path="/masters/scheduling">
                      <Route
                        path="/masters/scheduling/doctorListing"
                        element={<DoctorListing />}
                      />

                      <Route
                        path="/masters/scheduling/scheduling"
                        element={<ScheduleListing />}
                      />
                      <Route
                        path="/masters/scheduling/weekday"
                        element={<WeekDay />}
                      />
                      {/*  */}
                    </Route>

                    {/* House Keeping */}
                    <Route path="/houseKeeping">
                      <Route
                      path="/houseKeeping/wasteBagTransaction"
                      element={<WasteBagTransaction/>}
                      />
                    </Route>
                    {/* <Route
                      path="/OT/OTSchedualing"
                      element={<OTSchedualing />}
                    /> */}
                    {/* //New Routes// */}
                    <Route
                      path="/masters/operationtheater/consentmaster"
                      element={<ConsentMaster />}
                    />
                    <Route
                      path="/billing/patientbillinfo"
                      element={<PatientBillInfo />}
                    />
                    <Route
                      path="/masters/billing/packagecreation"
                      element={<PackageCreation />}
                    />
                    <Route
                      path="/pharmacy/stockAdjustment"
                      element={<StockAdjustment />}
                    />
                    {/* <Route
                        path="/billing/billsettlement"
                        element={<BillSettlement drawerOpen={open} />}
                      /> */}

                    {/* Reports */}
                    {/* <Route path="/reports" > */}

                    {reportsRoutes &&
                      reportsRoutes.map((routeElement, index) => {
                        const Component = routeElement.module;
                        return (
                          <>
                            {routeElement.routerLink !==
                            "/reports/transactionrevenue" ? (
                              <Route
                                path={routeElement.routerLink}
                                key={index}
                                element={
                                  <Reports
                                    routeElement={routeElement}
                                    handleDrawerOpen={handleDrawerOpen}
                                    handleDrawerClose={handleDrawerClose}
                                  />
                                }
                              />
                            ) : (
                              <Route
                                path={routeElement.routerLink}
                                key={index}
                                element={
                                  <IncomeReports
                                    routeElement={routeElement}
                                    handleDrawerOpen={handleDrawerOpen}
                                    handleDrawerClose={handleDrawerClose}
                                  />
                                }
                              />
                            )}
                          </>
                        );
                      })}
                    {/* <Route path="/reports/opd" element={<Reports />} />
                      <Route path="/reports/appointments" element={<Reports />} />
                      <Route path="/reports/transactionrevenue" element={<Reports />} /> */}

                    {/* </Route> */}
                    <Route path="*" element={<PageNotFound />} />
                  </Routes>
                  </React.Suspense>
                </>
                {/* )} */}
              </Box>
            </Box>

            {/* //Popup Module// */}
            <ModulesPopup
              modalOpen={modalOpen}
              handleClose={handleClose}
              searchValue={searchValue}
              setSearchValue={setSearchValue}
            />
          </div>
        )
      ) : (
        ""
      )}
    </>
  );
}
